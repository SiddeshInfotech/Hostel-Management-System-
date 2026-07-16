from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.complaint import Complaint
from app.models.student import Student

complaint_bp = Blueprint('complaint', __name__, url_prefix='/api/complaints')

@complaint_bp.route('', methods=['POST'])
def submit_complaint():
    data = request.get_json() or {}
    student_id = data.get('student_id')
    title = data.get('title', '').strip()
    description = data.get('description', '').strip()
    status = data.get('status', 'Pending').strip()

    if not student_id:
        return jsonify({"status": "error", "message": "Student ID is required"}), 400
    if not title:
        return jsonify({"status": "error", "message": "Complaint Title is required"}), 400
    if not description:
        return jsonify({"status": "error", "message": "Complaint Description is required"}), 400
    if status not in ['Pending', 'In Progress', 'Resolved']:
        return jsonify({"status": "error", "message": "Status must be Pending, In Progress, or Resolved"}), 400

    try:
        # Check student exists
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"status": "error", "message": "Student not found"}), 404

        new_complaint = Complaint(
            student_id=student_id,
            title=title,
            description=description,
            status=status
        )
        db.session.add(new_complaint)
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Complaint submitted successfully!",
            "complaint": new_complaint.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@complaint_bp.route('', methods=['GET'])
def get_all_complaints():
    try:
        complaints = Complaint.query.all()
        return jsonify({
            "status": "success",
            "complaints": [complaint.to_dict() for complaint in complaints]
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@complaint_bp.route('/<int:complaint_id>', methods=['GET'])
def get_complaint(complaint_id):
    try:
        complaint = Complaint.query.get(complaint_id)
        if not complaint:
            return jsonify({"status": "error", "message": "Complaint not found"}), 404
        return jsonify({
            "status": "success",
            "complaint": complaint.to_dict()
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@complaint_bp.route('/<int:complaint_id>/status', methods=['PUT'])
def update_complaint_status(complaint_id):
    try:
        complaint = Complaint.query.get(complaint_id)
        if not complaint:
            return jsonify({"status": "error", "message": "Complaint not found"}), 404

        data = request.get_json() or {}
        status = data.get('status', '').strip()

        if not status:
            return jsonify({"status": "error", "message": "Status is required"}), 400
        if status not in ['Pending', 'In Progress', 'Resolved']:
            return jsonify({"status": "error", "message": "Status must be Pending, In Progress, or Resolved"}), 400

        complaint.status = status
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Complaint status updated successfully!",
            "complaint": complaint.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@complaint_bp.route('/<int:complaint_id>', methods=['PUT'])
def update_complaint(complaint_id):
    try:
        complaint = Complaint.query.get(complaint_id)
        if not complaint:
            return jsonify({"status": "error", "message": "Complaint not found"}), 404

        data = request.get_json() or {}
        title = data.get('title')
        description = data.get('description')
        status = data.get('status')

        if title is not None:
            title = title.strip()
            if not title:
                return jsonify({"status": "error", "message": "Title cannot be empty"}), 400
            complaint.title = title

        if description is not None:
            description = description.strip()
            if not description:
                return jsonify({"status": "error", "message": "Description cannot be empty"}), 400
            complaint.description = description

        if status is not None:
            status = status.strip()
            if status not in ['Pending', 'In Progress', 'Resolved']:
                return jsonify({"status": "error", "message": "Status must be Pending, In Progress, or Resolved"}), 400
            complaint.status = status

        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Complaint updated successfully!",
            "complaint": complaint.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@complaint_bp.route('/<int:complaint_id>', methods=['DELETE'])
def delete_complaint(complaint_id):
    try:
        complaint = Complaint.query.get(complaint_id)
        if not complaint:
            return jsonify({"status": "error", "message": "Complaint not found"}), 404

        db.session.delete(complaint)
        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Complaint deleted successfully!"
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500
