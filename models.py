from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Initialize SQLAlchemy
db = SQLAlchemy()

# Donor model
class Donor(db.Model):
    __tablename__ = 'donors'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=True)
    phone = db.Column(db.String(15), nullable=True)
    address = db.Column(db.Text, nullable=True)

    # Relationship with the Donation model
    donations = db.relationship('Donation', back_populates='donor', cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Donor {self.name}>"

# Donation model
class Donation(db.Model):
    __tablename__ = 'donations'

    id = db.Column(db.Integer, primary_key=True)
    donor_id = db.Column(db.Integer, db.ForeignKey('donors.id'), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    donation_date = db.Column(db.Date, default=datetime.utcnow, nullable=False)

    # Relationship with the Donor model
    donor = db.relationship('Donor', back_populates='donations')

    def __repr__(self):
        return f"<Donation {self.amount} by Donor {self.donor_id} on {self.donation_date}>"