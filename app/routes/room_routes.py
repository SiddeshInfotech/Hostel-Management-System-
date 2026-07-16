from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.room import Room
from app.models.room_allocation import RoomAllocation

room_bp = Blueprint('room', __name__, url_prefix='/api/rooms')

@room_bp.route('', methods=['POST'])
def create_room():
    data = request.get_json() or {}
    room_number = data.get('room_number', '').strip()
    room_type = data.get('room_type', 'Double').strip()
    capacity = data.get('capacity')

    if not room_number:
        return jsonify({"status": "error", "message": "Room Number is required"}), 400
    if room_type not in ['Single', 'Double', 'Triple']:
        return jsonify({"status": "error", "message": "Room Type must be Single, Double, or Triple"}), 400
    if capacity is None or not isinstance(capacity, int) or capacity <= 0:
        return jsonify({"status": "error", "message": "Capacity must be a positive integer"}), 400

    try:
        # Check duplicate room number
        existing_room = Room.query.filter_by(room_number=room_number).first()
        if existing_room:
            return jsonify({"status": "error", "message": f"Room '{room_number}' already exists"}), 400

        new_room = Room(
            room_number=room_number,
            room_type=room_type,
            capacity=capacity,
            occupancy=0,
            status="Available"
        )
        db.session.add(new_room)
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Room created successfully!",
            "room": new_room.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@room_bp.route('', methods=['GET'])
def get_all_rooms():
    try:
        rooms = Room.query.all()
        return jsonify({
            "status": "success",
            "rooms": [room.to_dict() for room in rooms]
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@room_bp.route('/<int:room_id>', methods=['GET'])
def get_room(room_id):
    try:
        room = Room.query.get(room_id)
        if not room:
            return jsonify({"status": "error", "message": "Room not found"}), 404
        return jsonify({
            "status": "success",
            "room": room.to_dict()
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@room_bp.route('/<int:room_id>', methods=['PUT'])
def update_room(room_id):
    try:
        room = Room.query.get(room_id)
        if not room:
            return jsonify({"status": "error", "message": "Room not found"}), 404

        data = request.get_json() or {}
        room_number = data.get('room_number')
        room_type = data.get('room_type')
        capacity = data.get('capacity')
        status = data.get('status')

        if room_number is not None:
            room_number = room_number.strip()
            if not room_number:
                return jsonify({"status": "error", "message": "Room Number cannot be empty"}), 400
            
            # Check duplicate if room_number is changed
            if room_number != room.room_number:
                existing_room = Room.query.filter_by(room_number=room_number).first()
                if existing_room:
                    return jsonify({"status": "error", "message": f"Room '{room_number}' already exists"}), 400
                room.room_number = room_number

        if room_type is not None:
            room_type = room_type.strip()
            if room_type not in ['Single', 'Double', 'Triple']:
                return jsonify({"status": "error", "message": "Room Type must be Single, Double, or Triple"}), 400
            room.room_type = room_type

        if capacity is not None:
            if not isinstance(capacity, int) or capacity <= 0:
                return jsonify({"status": "error", "message": "Capacity must be a positive integer"}), 400
            # Ensure capacity is not updated below current occupancy
            if capacity < room.occupancy:
                return jsonify({
                    "status": "error", 
                    "message": f"Capacity cannot be updated below current occupancy of {room.occupancy}"
                }), 400
            room.capacity = capacity

        if status is not None:
            status = status.strip()
            if status not in ['Available', 'Full', 'Under Maintenance']:
                return jsonify({"status": "error", "message": "Invalid Room Status"}), 400
            room.status = status

        # Re-evaluate room status based on updated occupancy
        if room.occupancy >= room.capacity:
            room.status = 'Full'
        elif room.status == 'Full':
            room.status = 'Available'

        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Room updated successfully!",
            "room": room.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@room_bp.route('/<int:room_id>', methods=['DELETE'])
def delete_room(room_id):
    try:
        room = Room.query.get(room_id)
        if not room:
            return jsonify({"status": "error", "message": "Room not found"}), 404

        # Prevent deletion if there are active allocations or occupancy is > 0
        active_allocations = RoomAllocation.query.filter_by(room_id=room_id, status='Active').count()
        if active_allocations > 0 or room.occupancy > 0:
            return jsonify({
                "status": "error",
                "message": "Cannot delete room. Room has active allocations or occupied beds."
            }), 400

        db.session.delete(room)
        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Room deleted successfully!"
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500
