import datetime
from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.room_allocation import RoomAllocation
from app.models.room import Room
from app.models.student import Student

allocation_bp = Blueprint('allocation', __name__, url_prefix='/api/allocations')

@allocation_bp.route('', methods=['POST'])
def allocate_room():
    data = request.get_json(silent=True) or {}
    student_id = data.get('student_id')
    room_id = data.get('room_id')
    allocation_date_str = data.get('allocation_date')

    if not student_id:
        return jsonify({"status": "error", "message": "Student ID is required"}), 400
    if not room_id:
        return jsonify({"status": "error", "message": "Room ID is required"}), 400

    # Parse allocation date
    if allocation_date_str:
        try:
            allocation_date = datetime.datetime.strptime(allocation_date_str, '%Y-%m-%d').date()
        except ValueError:
            return jsonify({"status": "error", "message": "Allocation date must be in YYYY-MM-DD format"}), 400
    else:
        allocation_date = datetime.date.today()

    try:
        # 1. Verify Student exists
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"status": "error", "message": "Student not found"}), 404

        # 2. Verify Room exists
        room = Room.query.get(room_id)
        if not room:
            return jsonify({"status": "error", "message": "Room not found"}), 404

        # 3. Check if Student already has an ACTIVE allocation
        existing_allocation = RoomAllocation.query.filter_by(student_id=student_id, status='Active').first()
        if existing_allocation:
            return jsonify({
                "status": "error",
                "message": "Student already has an active room allocation. Deallocate first."
            }), 400

        # 4. Check if Room is full
        if room.occupancy >= room.capacity or room.status == 'Full':
            return jsonify({"status": "error", "message": "Room is already at full capacity"}), 400
        if room.status == 'Under Maintenance':
            return jsonify({"status": "error", "message": "Room is under maintenance and cannot be allocated"}), 400

        # 5. Perform Allocation
        new_allocation = RoomAllocation(
            student_id=student_id,
            room_id=room_id,
            allocation_date=allocation_date,
            status='Active'
        )
        db.session.add(new_allocation)

        # 6. Auto-increment occupancy & update status
        room.occupancy += 1
        if room.occupancy >= room.capacity:
            room.status = 'Full'

        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Room allocated successfully!",
            "allocation": new_allocation.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@allocation_bp.route('', methods=['GET'])
def get_all_allocations():
    try:
        allocations = RoomAllocation.query.all()
        return jsonify({
            "status": "success",
            "allocations": [alloc.to_dict() for alloc in allocations]
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@allocation_bp.route('/<int:alloc_id>', methods=['GET'])
def get_allocation(alloc_id):
    try:
        alloc = RoomAllocation.query.get(alloc_id)
        if not alloc:
            return jsonify({"status": "error", "message": "Allocation not found"}), 404
        return jsonify({
            "status": "success",
            "allocation": alloc.to_dict()
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@allocation_bp.route('/<int:alloc_id>/deallocate', methods=['POST'])
def deallocate_room(alloc_id):
    try:
        alloc = RoomAllocation.query.get(alloc_id)
        if not alloc:
            return jsonify({"status": "error", "message": "Allocation not found"}), 404
        
        if alloc.status == 'Terminated':
            return jsonify({"status": "error", "message": "Allocation is already terminated"}), 400

        data = request.get_json(silent=True) or {}
        leave_date_str = data.get('leave_date')

        if leave_date_str:
            try:
                leave_date = datetime.datetime.strptime(leave_date_str, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({"status": "error", "message": "Leave date must be in YYYY-MM-DD format"}), 400
        else:
            leave_date = datetime.date.today()

        # Update allocation details
        alloc.status = 'Terminated'
        alloc.leave_date = leave_date

        # Auto-decrement occupancy & update status
        room = Room.query.get(alloc.room_id)
        if room:
            if room.occupancy > 0:
                room.occupancy -= 1
            if room.occupancy < room.capacity and room.status == 'Full':
                room.status = 'Available'

        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Room deallocated successfully!",
            "allocation": alloc.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@allocation_bp.route('/<int:alloc_id>', methods=['PUT'])
def update_allocation(alloc_id):
    try:
        alloc = RoomAllocation.query.get(alloc_id)
        if not alloc:
            return jsonify({"status": "error", "message": "Allocation not found"}), 404

        data = request.get_json(silent=True) or {}
        allocation_date_str = data.get('allocation_date')
        leave_date_str = data.get('leave_date')
        status = data.get('status')

        if allocation_date_str:
            try:
                alloc.allocation_date = datetime.datetime.strptime(allocation_date_str, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({"status": "error", "message": "Allocation date must be in YYYY-MM-DD format"}), 400

        if leave_date_str:
            try:
                alloc.leave_date = datetime.datetime.strptime(leave_date_str, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({"status": "error", "message": "Leave date must be in YYYY-MM-DD format"}), 400

        if status is not None:
            status = status.strip()
            if status not in ['Active', 'Terminated']:
                return jsonify({"status": "error", "message": "Status must be Active or Terminated"}), 400
            
            # If manually shifting status, adjust room occupancy accordingly
            if status != alloc.status:
                room = Room.query.get(alloc.room_id)
                if room:
                    if status == 'Terminated':
                        if room.occupancy > 0:
                            room.occupancy -= 1
                        if room.status == 'Full':
                            room.status = 'Available'
                    elif status == 'Active':
                        if room.occupancy >= room.capacity:
                            return jsonify({"status": "error", "message": "Target Room is full"}), 400
                        room.occupancy += 1
                        if room.occupancy >= room.capacity:
                            room.status = 'Full'
                alloc.status = status

        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Allocation updated successfully!",
            "allocation": alloc.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@allocation_bp.route('/<int:alloc_id>', methods=['DELETE'])
def delete_allocation(alloc_id):
    try:
        alloc = RoomAllocation.query.get(alloc_id)
        if not alloc:
            return jsonify({"status": "error", "message": "Allocation not found"}), 404

        # If deleted allocation is Active, decrement room occupancy
        if alloc.status == 'Active':
            room = Room.query.get(alloc.room_id)
            if room:
                if room.occupancy > 0:
                    room.occupancy -= 1
                if room.status == 'Full':
                    room.status = 'Available'

        db.session.delete(alloc)
        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Allocation deleted successfully!"
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

