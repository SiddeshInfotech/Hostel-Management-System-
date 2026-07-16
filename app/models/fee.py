from app.extensions import db

class Fee(db.Model):
    """
    Fee Model representing the 'fees' database table.
    """
    __tablename__ = 'fees'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id', ondelete='CASCADE', onupdate='CASCADE'), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    payment_date = db.Column(db.Date, nullable=True)
    status = db.Column(db.Enum('Paid', 'Unpaid', 'Overdue'), default='Unpaid', nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())

    # Relationship with Student
    student = db.relationship('Student', back_populates='fees')

    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'amount': float(self.amount) if self.amount else 0.0,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'payment_date': self.payment_date.isoformat() if self.payment_date else None,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
