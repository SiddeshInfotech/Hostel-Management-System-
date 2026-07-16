from app.extensions import db

class RoomAllocation(db.Model):
    """
    RoomAllocation Model representing the 'room_allocations' database table.
    """
    __tablename__ = 'room_allocations'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id', ondelete='CASCADE', onupdate='CASCADE'), unique=True, nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id', ondelete='RESTRICT', onupdate='CASCADE'), nullable=False)
    allocation_date = db.Column(db.Date, nullable=False)
    leave_date = db.Column(db.Date, nullable=True)
    status = db.Column(db.Enum('Active', 'Terminated'), default='Active', nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())

    # Relationships
    student = db.relationship('Student', back_populates='room_allocation')
    room = db.relationship('Room', back_populates='allocations')

    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'room_id': self.room_id,
            'allocation_date': self.allocation_date.isoformat() if self.allocation_date else None,
            'leave_date': self.leave_date.isoformat() if self.leave_date else None,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
