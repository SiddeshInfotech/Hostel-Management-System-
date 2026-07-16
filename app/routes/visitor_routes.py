import re
import datetime
from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.visitor import Visitor
from app.models.student import Student

visitor_bp = Blueprint('visitor', __name__, url_prefix='/api/visitors')

# Helper function to validate 10-digit phone number
def is_valid_mobile(phone):
    return re.match(r'^\d{10}$', phone) is not None

@visitor_bp.route('', methods=['POST'])
def register_visitor():
    data = request.get_json() or {}
    student_id = data.get('student_id')
    name = data.get('name', '').strip()
    relationship = data.get('relationship', '').strip()
    phone = data.get('phone', '').strip()
    visit_date_str = data.get('visit_date')
    check_in_time_str = data.get('check_in_time')
    check_out_time_str = data.get('check_out_time')

    if not student_id:
        return jsonify({"status": "error", "message": "Student ID is required"}), 400
    if not name:
        return jsonify({"status": "error", "message": "Visitor Name is required"}), 400
    if not relationship:
        return jsonify({"status": "error", "message": "Relationship is required"}), 400
    if not phone:
        return jsonify({"status": "error", "message": "Phone number is required"}), 400
    
    # Validate 10-digit mobile number
    if not is_valid_mobile(phone):
        return jsonify({"status": "error", "message": "Mobile number must be exactly 10 digits"}), 400

    # Parse dates & times
    try:
        if visit_date_str:
            visit_date = datetime.datetime.strptime(visit_date_str, '%Y-%m-%d').date()
        else:
            visit_date = datetime.date.today()

        if check_in_time_str:
            check_in_time = datetime.datetime.strptime(check_in_time_str, '%H:%M:%S').time()
        else:
            check_in_time = datetime.datetime.now().time()

        check_out_time = None
        if check_out_time_str:
            check_out_time = datetime.datetime.strptime(check_out_time_str, '%H:%M:%S').time()
    except ValueError:
        return jsonify({
            "status": "error", 
            "message": "Invalid formats. Use YYYY-MM-DD for dates and HH:MM:SS for times"
        }), 400

    try:
        # Check student exists
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"status": "error", "message": "Student not found"}), 404

        new_visitor = Visitor(
            student_id=student_id,
            name=name,
            relationship=relationship,
            phone=phone,
            visit_date=visit_date,
            check_in_time=check_in_time,
            check_out_time=check_out_time
        )
        db.session.add(new_visitor)
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Visitor registered successfully!",
            "visitor": new_visitor.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@visitor_bp.route('', methods=['GET'])
def get_all_visitors():
    try:
        visitors = Visitor.query.all()
        return jsonify({
            "status": "success",
            "visitors": [visitor.to_dict() for visitor in visitors]
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@visitor_bp.route('/<int:visitor_id>', methods=['GET'])
def get_visitor(visitor_id):
    try:
        visitor = Visitor.query.get(visitor_id)
        if not visitor:
            return jsonify({"status": "error", "message": "Visitor not found"}), 404
        return jsonify({
            "status": "success",
            "visitor": visitor.to_dict()
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@visitor_bp.route('/<int:visitor_id>/checkout', methods=['POST'])
def checkout_visitor(visitor_id):
    try:
        visitor = Visitor.query.get(visitor_id)
        if not visitor:
            return jsonify({"status": "error", "message": "Visitor not found"}), 404
        
        if visitor.check_out_time is not None:
            return jsonify({"status": "error", "message": "Visitor has already checked out"}), 400

        data = request.get_json(silent=True) or {}
        check_out_str = data.get('check_out_time')

        if check_out_str:
            try:
                check_out_time = datetime.datetime.strptime(check_out_str, '%H:%M:%S').time()
            except ValueError:
                return jsonify({"status": "error", "message": "Check-out time format must be HH:MM:SS"}), 400
        else:
            check_out_time = datetime.datetime.now().time()

        visitor.check_out_time = check_out_time
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Visitor checked out successfully!",
            "visitor": visitor.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@visitor_bp.route('/<int:visitor_id>', methods=['PUT'])
def update_visitor(visitor_id):
    try:
        visitor = Visitor.query.get(visitor_id)
        if not visitor:
            return jsonify({"status": "error", "message": "Visitor not found"}), 404

        data = request.get_json() or {}
        name = data.get('name')
        relationship = data.get('relationship')
        phone = data.get('phone')
        visit_date_str = data.get('visit_date')
        check_in_str = data.get('check_in_time')
        check_out_str = data.get('check_out_time')

        if name is not None:
            name = name.strip()
            if not name:
                return jsonify({"status": "error", "message": "Name cannot be empty"}), 400
            visitor.name = name

        if relationship is not None:
            relationship = relationship.strip()
            if not relationship:
                return jsonify({"status": "error", "message": "Relationship cannot be empty"}), 400
            visitor.relationship = relationship

        if phone is not None:
            phone = phone.strip()
            if not phone:
                return jsonify({"status": "error", "message": "Phone number cannot be empty"}), 400
            if not is_valid_mobile(phone):
                return jsonify({"status": "error", "message": "Mobile number must be exactly 10 digits"}), 400
            visitor.phone = phone

        try:
            if visit_date_str:
                visitor.visit_date = datetime.datetime.strptime(visit_date_str, '%Y-%m-%d').date()
            if check_in_str:
                visitor.check_in_time = datetime.datetime.strptime(check_in_str, '%H:%M:%S').time()
            if check_out_str:
                visitor.check_out_time = datetime.datetime.strptime(check_out_str, '%H:%M:%S').time()
        except ValueError:
            return jsonify({
                "status": "error", 
                "message": "Invalid formats. Use YYYY-MM-DD for dates and HH:MM:SS for times"
            }), 400

        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Visitor record updated successfully!",
            "visitor": visitor.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@visitor_bp.route('/<int:visitor_id>', methods=['DELETE'])
def delete_visitor(visitor_id):
    try:
        visitor = Visitor.query.get(visitor_id)
        if not visitor:
            return jsonify({"status": "error", "message": "Visitor not found"}), 404

        db.session.delete(visitor)
        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Visitor record deleted successfully!"
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500
