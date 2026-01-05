
from t3.extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def to_dict(self):
        return {"id": self.id, "username": self.username, "email": self.email}
    
    def __init__(self, username, email):
        self.username = username
        self.email = email



class Permit(db.Model):
    __tablename__ = "permit"

    id = db.Column(db.Integer, primary_key=True)

class Violation(db.Model):
    __tablename__ = "violation"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    description = db.Column(db.String(120),  nullable=False)
    fee = db.Column(db.Integer,  nullable=False)

class Ticket(db.Model):
    __tablename__ = "ticket"

    id = db.Column(db.Integer, primary_key=True)
    balance = db.Column(db.Integer,nullable=False )
    
class Zone(db.Model):
    __tablename__ = "zone"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    
class ParkingLot(db.Model):
    __tablename__ = "parking_lot"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    zone = db.Column(db.Integer, primary_key=True)
    
class Vehicle(db.Model):
    __tablename__ = "vehicle"

    id = db.Column(db.Integer, primary_key=True)
    plateNo = db.Column(db.String(25), unique=True, nullable=False)
    make = db.Column(db.String(120),  nullable=False)
    model = db.Column(db.String(120),  nullable=False)
    state = db.Column(db.String(120),  nullable=False)
    