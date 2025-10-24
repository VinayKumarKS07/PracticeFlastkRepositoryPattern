from models.UserModel import UserModel
from repositories.UserRepository import UserRepository

class UserService:

    def __init__(self,user:UserRepository):
        self.user_repository=user
        
    def get_all_users(self):
        return self.user_repository.get_all_users()

  
    def get_user_by_id(self,user_id):
        return self.user_repository.get_user_by_id(user_id)

  
    def add_user(self,name, email):
        return self.user_repository.add_user(name, email)