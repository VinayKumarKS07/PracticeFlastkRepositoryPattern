from db import db

class UserModel(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name=db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

