from app.extensions import db

class Student(db.Model):
    """
    Student Model representing the 'students' database table.
    """
    __tablename__ = 'students'

    # Auto-incrementing primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    phone = db.Column(db.String(15), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())

    # Relationships (Cascade on delete student)
    room_allocation = db.relationship('RoomAllocation', back_populates='student', uselist=False, cascade='all, delete-orphan')
    fees = db.relationship('Fee', back_populates='student', cascade='all, delete-orphan')
    complaints = db.relationship('Complaint', back_populates='student', cascade='all, delete-orphan')
    visitors = db.relationship('Visitor', back_populates='student', cascade='all, delete-orphan')

    def to_dict(self):
        """
        Helper method to serialize the object to a dictionary.
        Note: password_hash is excluded for security reasons.
        """
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
