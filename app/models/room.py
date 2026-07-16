from app.extensions import db

class Room(db.Model):
    """
    Room Model representing the 'rooms' database table.
    """
    __tablename__ = 'rooms'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    room_number = db.Column(db.String(10), unique=True, nullable=False)
    room_type = db.Column(db.Enum('Single', 'Double', 'Triple'), default='Double', nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    occupancy = db.Column(db.Integer, default=0, nullable=False)
    status = db.Column(db.Enum('Available', 'Full', 'Under Maintenance'), default='Available', nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())

    # Relationship with RoomAllocation
    allocations = db.relationship('RoomAllocation', back_populates='room')

    def to_dict(self):
        return {
            'id': self.id,
            'room_number': self.room_number,
            'room_type': self.room_type,
            'capacity': self.capacity,
            'occupancy': self.occupancy,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
