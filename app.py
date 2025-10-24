from flask import Flask, jsonify
from flask_restful import Api, Resource
from db import db 
from resources.UserResource import UserResource
app = Flask(__name__);
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
api = Api(app);
db.init_app(app)



api.add_resource(UserResource, '/users')

if __name__ == '__main__':
    app.run(debug=True)

