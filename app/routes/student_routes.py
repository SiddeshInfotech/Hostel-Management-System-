import re
from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db
from app.models.student import Student

# Create a Blueprint for student routes
student_bp = Blueprint('student', __name__, url_prefix='/api/students')

# Helper function to validate email format
def is_valid_email(email):
    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(email_regex, email) is not None

@student_bp.route('/register', methods=['POST'])
def register_student():
    """
    API endpoint to register a new student with validation and password hashing.
    Expected JSON payload: 
    { 
        "name": "John Doe", 
        "email": "john@example.com", 
        "phone": "1234567890",
        "password": "Password123",
        "confirm_password": "Password123"
    }
    """
    # Fetch JSON data from request body
    data = request.get_json() or {}

    # Extract fields from the request data
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    phone = data.get('phone', '').strip()
    password = data.get('password', '')
    confirm_password = data.get('confirm_password', '')

    # 1. Validation: Check if any field is empty
    if not name:
        return jsonify({"status": "error", "message": "Full Name is required"}), 400
    if not email:
        return jsonify({"status": "error", "message": "Email address is required"}), 400
    if not phone:
        return jsonify({"status": "error", "message": "Phone Number is required"}), 400
    if not password:
        return jsonify({"status": "error", "message": "Password is required"}), 400
    if not confirm_password:
        return jsonify({"status": "error", "message": "Confirm Password is required"}), 400

    # 2. Validation: Check email format
    if not is_valid_email(email):
        return jsonify({"status": "error", "message": "Invalid email address format"}), 400

    # 3. Validation: Password strength (minimum 6 characters)
    if len(password) < 6:
        return jsonify({"status": "error", "message": "Password must be at least 6 characters long"}), 400

    # 4. Validation: Check if password matches confirm password
    if password != confirm_password:
        return jsonify({"status": "error", "message": "Password and Confirm Password do not match"}), 400

    try:
        # 5. Check if a student with the same email already exists
        existing_student = Student.query.filter_by(email=email).first()
        if existing_student:
            return jsonify({
                "status": "error",
                "message": "Student with this email already registered"
            }), 400

        # 6. Hash the password securely
        hashed_password = generate_password_hash(password)

        # 7. Create a new Student database record instance
        new_student = Student(
            name=name,
            email=email,
            phone=phone,
            password_hash=hashed_password
        )

        # Add new student to the database session and commit
        db.session.add(new_student)
        db.session.commit()

        # Return success response
        return jsonify({
            "status": "success",
            "message": "Student registered successfully!",
            "student": new_student.to_dict()
        }), 201

    except Exception as e:
        # Rollback in case of database failure
        db.session.rollback()
        return jsonify({
            "status": "error",
            "message": "Failed to register student",
            "details": str(e)
        }), 500

@student_bp.route('/login', methods=['POST'])
def login_student():
    """
    API endpoint for student authentication.
    Expected JSON payload: { "email": "john@example.com", "password": "Password123" }
    """
    data = request.get_json() or {}

    email = data.get('email', '').strip()
    password = data.get('password', '')

    # 1. Validation: Ensure both fields are provided
    if not email:
        return jsonify({"status": "error", "message": "Email is required"}), 400
    if not password:
        return jsonify({"status": "error", "message": "Password is required"}), 400

    try:
        # 2. Lookup student by email
        student = Student.query.filter_by(email=email).first()

        # 3. If student not found or password doesn't match
        if not student or not check_password_hash(student.password_hash, password):
            return jsonify({"status": "error", "message": "Invalid email or password"}), 401

        # 4. Successful login
        return jsonify({
            "status": "success",
            "message": "Login successful!",
            "student": student.to_dict()
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": "An error occurred during login",
            "details": str(e)
        }), 500

@student_bp.route('', methods=['GET'])
def get_all_students():
    try:
        students = Student.query.all()
        return jsonify({
            "status": "success",
            "students": [student.to_dict() for student in students]
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@student_bp.route('/<int:student_id>', methods=['GET'])
def get_student(student_id):
    try:
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"status": "error", "message": "Student not found"}), 404
        return jsonify({
            "status": "success",
            "student": student.to_dict()
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@student_bp.route('/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    try:
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"status": "error", "message": "Student not found"}), 404

        data = request.get_json() or {}
        name = data.get('name')
        email = data.get('email')
        phone = data.get('phone')

        if name is not None:
            name = name.strip()
            if not name:
                return jsonify({"status": "error", "message": "Name cannot be empty"}), 400
            student.name = name

        if email is not None:
            email = email.strip()
            if not email:
                return jsonify({"status": "error", "message": "Email cannot be empty"}), 400
            if not is_valid_email(email):
                return jsonify({"status": "error", "message": "Invalid email address format"}), 400
            
            # Check duplicate email
            if email != student.email:
                existing = Student.query.filter_by(email=email).first()
                if existing:
                    return jsonify({"status": "error", "message": "Student with this email already registered"}), 400
                student.email = email

        if phone is not None:
            phone = phone.strip()
            if not phone:
                return jsonify({"status": "error", "message": "Phone number cannot be empty"}), 400
            student.phone = phone

        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Student updated successfully!",
            "student": student.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@student_bp.route('/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    try:
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"status": "error", "message": "Student not found"}), 404

        # If student has an active allocation, decrement room occupancy
        if student.room_allocation and student.room_allocation.status == 'Active':
            from app.models.room import Room
            room = Room.query.get(student.room_allocation.room_id)
            if room:
                if room.occupancy > 0:
                    room.occupancy -= 1
                if room.status == 'Full':
                    room.status = 'Available'

        db.session.delete(student)
        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Student deleted successfully!"
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500
