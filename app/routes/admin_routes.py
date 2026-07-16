import datetime
from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db
from app.models.admin import Admin
from app.models.student import Student
from app.models.room import Room
from app.models.fee import Fee
from app.models.complaint import Complaint
from app.models.visitor import Visitor

admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')

@admin_bp.route('/login', methods=['POST'])
def admin_login():
    data = request.get_json() or {}
    email = data.get('email', '').strip()
    password = data.get('password', '')

    if not email or not password:
        return jsonify({"status": "error", "message": "Email and Password are required"}), 400

    try:
        admin = Admin.query.filter_by(email=email).first()
        if not admin or not check_password_hash(admin.password_hash, password):
            return jsonify({"status": "error", "message": "Invalid admin email or password"}), 401

        return jsonify({
            "status": "success",
            "message": "Admin login successful!",
            "admin": admin.to_dict()
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@admin_bp.route('/profile/<int:admin_id>', methods=['GET'])
def admin_profile(admin_id):
    try:
        admin = Admin.query.get(admin_id)
        if not admin:
            return jsonify({"status": "error", "message": "Admin not found"}), 404
        return jsonify({
            "status": "success",
            "admin": admin.to_dict()
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@admin_bp.route('/change-password', methods=['POST'])
def admin_change_password():
    data = request.get_json() or {}
    admin_id = data.get('admin_id')
    current_password = data.get('current_password', '')
    new_password = data.get('new_password', '')
    confirm_password = data.get('confirm_password', '')

    if not admin_id or not current_password or not new_password or not confirm_password:
        return jsonify({"status": "error", "message": "All fields are required"}), 400
    
    if len(new_password) < 6:
        return jsonify({"status": "error", "message": "New password must be at least 6 characters long"}), 400

    if new_password != confirm_password:
        return jsonify({"status": "error", "message": "New password and Confirm Password do not match"}), 400

    try:
        admin = Admin.query.get(admin_id)
        if not admin:
            return jsonify({"status": "error", "message": "Admin not found"}), 404

        if not check_password_hash(admin.password_hash, current_password):
            return jsonify({"status": "error", "message": "Incorrect current password"}), 401

        admin.password_hash = generate_password_hash(new_password)
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Password changed successfully!"
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@admin_bp.route('/dashboard', methods=['GET'])
def get_dashboard_summary():
    try:
        # Total Students
        total_students = Student.query.count()

        # Total Rooms
        total_rooms = Room.query.count()

        # Available Rooms (occupancy < capacity and status is Available)
        available_rooms = Room.query.filter_by(status='Available').count()

        # Occupied Rooms (status is Full)
        occupied_rooms = Room.query.filter_by(status='Full').count()

        # Pending Fees count (status is Unpaid or Overdue)
        pending_fees = Fee.query.filter(Fee.status.in_(['Unpaid', 'Overdue'])).count()

        # Pending Complaints count (status is Pending)
        pending_complaints = Complaint.query.filter_by(status='Pending').count()

        # Today's Visitors count
        today = datetime.date.today()
        todays_visitors = Visitor.query.filter_by(visit_date=today).count()

        return jsonify({
            "status": "success",
            "dashboard": {
                "total_students": total_students,
                "total_rooms": total_rooms,
                "available_rooms": available_rooms,
                "occupied_rooms": occupied_rooms,
                "pending_fees": pending_fees,
                "pending_complaints": pending_complaints,
                "todays_visitors": todays_visitors
            }
        }), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@admin_bp.route('/profile/<int:admin_id>', methods=['PUT'])
def admin_update_profile(admin_id):
    try:
        admin = Admin.query.get(admin_id)
        if not admin:
            return jsonify({"status": "error", "message": "Admin not found"}), 404

        data = request.get_json() or {}
        name = data.get('name')
        email = data.get('email')

        if name is not None:
            name = name.strip()
            if not name:
                return jsonify({"status": "error", "message": "Name cannot be empty"}), 400
            admin.name = name

        if email is not None:
            email = email.strip()
            if not email:
                return jsonify({"status": "error", "message": "Email cannot be empty"}), 400
            
            # Check duplicate email
            if email != admin.email:
                existing = Admin.query.filter_by(email=email).first()
                if existing:
                    return jsonify({"status": "error", "message": "Admin with this email already exists"}), 400
                admin.email = email

        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Admin profile updated successfully!",
            "admin": admin.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@admin_bp.route('/profile/<int:admin_id>', methods=['DELETE'])
def admin_delete_profile(admin_id):
    try:
        admin = Admin.query.get(admin_id)
        if not admin:
            return jsonify({"status": "error", "message": "Admin not found"}), 404

        # Enforce that we don't delete the last admin, but wait! We can have a seed admin for testing, so we can delete admin as long as it's not the only admin.
        total_admins = Admin.query.count()
        if total_admins <= 1:
            return jsonify({"status": "error", "message": "Cannot delete the only administrator account"}), 400

        db.session.delete(admin)
        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Admin account deleted successfully!"
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

