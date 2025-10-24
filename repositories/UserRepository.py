from models.UserModel import UserModel
from db import db

class UserRepository:

    @staticmethod
    def get_all_users():
        return UserModel.query.all()

    @staticmethod
    def get_user_by_id(user_id):
        return UserModel.query.filter_by(id=user_id).first()

    @staticmethod
    def add_user(name, email):
        new_user = UserModel(name=name, email=email)
        db.session.add(new_user)
        db.session.commit()
        return new_user
    
