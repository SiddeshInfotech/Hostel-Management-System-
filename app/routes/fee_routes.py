import datetime
from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.fee import Fee
from app.models.student import Student

fee_bp = Blueprint('fee', __name__, url_prefix='/api/fees')

@fee_bp.route('', methods=['POST'])
def create_fee():
    data = request.get_json() or {}
    student_id = data.get('student_id')
    amount = data.get('amount')
    due_date_str = data.get('due_date')
    status = data.get('status', 'Unpaid').strip()

    if not student_id:
        return jsonify({"status": "error", "message": "Student ID is required"}), 400
    if amount is None or not (isinstance(amount, (int, float)) or str(amount).replace('.', '', 1).isdigit()) or float(amount) <= 0:
        return jsonify({"status": "error", "message": "Amount must be a positive number"}), 400
    if not due_date_str:
        return jsonify({"status": "error", "message": "Due date is required"}), 400

    try:
        due_date = datetime.datetime.strptime(due_date_str, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({"status": "error", "message": "Due date must be in YYYY-MM-DD format"}), 400

    if status not in ['Paid', 'Unpaid', 'Overdue']:
        return jsonify({"status": "error", "message": "Status must be Paid, Unpaid, or Overdue"}), 400

    try:
        # Check student exists
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"status": "error", "message": "Student not found"}), 404

        payment_date = None
        if status == 'Paid':
            payment_date_str = data.get('payment_date')
            if payment_date_str:
                try:
                    payment_date = datetime.datetime.strptime(payment_date_str, '%Y-%m-%d').date()
                except ValueError:
                    return jsonify({"status": "error", "message": "Payment date must be YYYY-MM-DD"}), 400
            else:
                payment_date = datetime.date.today()

        new_fee = Fee(
            student_id=student_id,
            amount=amount,
            due_date=due_date,
            payment_date=payment_date,
            status=status
        )
        db.session.add(new_fee)
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Fee added successfully!",
            "fee": new_fee.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@fee_bp.route('', methods=['GET'])
def get_all_fees():
    student_id = request.args.get('student_id', type=int)
    try:
        if student_id:
            fees = Fee.query.filter_by(student_id=student_id).all()
        else:
            fees = Fee.query.all()
        return jsonify({
            "status": "success",
            "fees": [fee.to_dict() for fee in fees]
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@fee_bp.route('/<int:fee_id>', methods=['GET'])
def get_fee(fee_id):
    try:
        fee = Fee.query.get(fee_id)
        if not fee:
            return jsonify({"status": "error", "message": "Fee record not found"}), 404
        return jsonify({
            "status": "success",
            "fee": fee.to_dict()
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@fee_bp.route('/<int:fee_id>/pay', methods=['POST'])
def pay_fee(fee_id):
    try:
        fee = Fee.query.get(fee_id)
        if not fee:
            return jsonify({"status": "error", "message": "Fee record not found"}), 404
        
        if fee.status == 'Paid':
            return jsonify({"status": "error", "message": "Fee has already been paid"}), 400

        data = request.get_json(silent=True) or {}
        payment_date_str = data.get('payment_date')

        if payment_date_str:
            try:
                payment_date = datetime.datetime.strptime(payment_date_str, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({"status": "error", "message": "Payment date must be in YYYY-MM-DD format"}), 400
        else:
            payment_date = datetime.date.today()

        fee.status = 'Paid'
        fee.payment_date = payment_date
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Fee marked as Paid successfully!",
            "fee": fee.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@fee_bp.route('/<int:fee_id>', methods=['PUT'])
def update_fee(fee_id):
    try:
        fee = Fee.query.get(fee_id)
        if not fee:
            return jsonify({"status": "error", "message": "Fee record not found"}), 404

        data = request.get_json() or {}
        amount = data.get('amount')
        due_date_str = data.get('due_date')
        payment_date_str = data.get('payment_date')
        status = data.get('status')

        if amount is not None:
            if not (isinstance(amount, (int, float)) or str(amount).replace('.', '', 1).isdigit()) or float(amount) <= 0:
                return jsonify({"status": "error", "message": "Amount must be a positive number"}), 400
            fee.amount = amount

        if due_date_str:
            try:
                fee.due_date = datetime.datetime.strptime(due_date_str, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({"status": "error", "message": "Due date must be YYYY-MM-DD"}), 400

        if payment_date_str:
            try:
                fee.payment_date = datetime.datetime.strptime(payment_date_str, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({"status": "error", "message": "Payment date must be YYYY-MM-DD"}), 400

        if status is not None:
            status = status.strip()
            if status not in ['Paid', 'Unpaid', 'Overdue']:
                return jsonify({"status": "error", "message": "Status must be Paid, Unpaid, or Overdue"}), 400
            fee.status = status
            if status == 'Paid' and not fee.payment_date:
                fee.payment_date = datetime.date.today()
            elif status != 'Paid':
                fee.payment_date = None

        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Fee record updated successfully!",
            "fee": fee.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@fee_bp.route('/<int:fee_id>', methods=['DELETE'])
def delete_fee(fee_id):
    try:
        fee = Fee.query.get(fee_id)
        if not fee:
            return jsonify({"status": "error", "message": "Fee record not found"}), 404

        db.session.delete(fee)
        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Fee record deleted successfully!"
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500
