from flask_restful import Resource, reqparse
from models.UserModel import UserModel  
from services.UserService import UserService
from repositories.UserRepository import UserRepository

userargs = reqparse.RequestParser()
userargs.add_argument("name", type=str, help="Name of the user is required", required=True)
userargs.add_argument("email", type=str, help="Email of the user is required", required=True)




class UserResource(Resource):
    def __init__(self):
        self.user_service = UserService(UserRepository())

    def get_All_users(self):
        return self.user_service.get_all_users()


    def get(self, user_id=None):
        if user_id:
            user = self.user_service.get_user_by_id(user_id)
            if user:
                return {'id': user.id, 'name': user.name, 'email': user.email}, 200
            return {'message': 'User not found'}, 404
        else:
            users = self.user_service.get_all_users()
            return [{'id': user.id, 'name': user.name, 'email': user.email} for user in users], 200

    def post(self):
        from flask import request
        args = userargs.parse_args(); 
        name = args['name'];
        email =args['email'];
        if not name or not email:
            return {'message': 'Name and email are required'}, 400
        new_user = self.user_service.add_user(name, email)
        return {'id': new_user.id, 'name': new_user.name, 'email': new_user.email}, 201