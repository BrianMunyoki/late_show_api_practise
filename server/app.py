from flask import Flask
from flask_migrate import Migrate
from flask_restful import Api
from models import db

app =Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///app.db" #configuring a database connection to the local file app.db
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False #disabling modification tracking to use less  memory
db.init_app(app) # initialize the flask application to use the database
migrate=Migrate(app,db) #create a migrate object to manage sechema modificatins

api=Api(app)
@app.route("/")
def hello():
    return "hello world!"

if __name__=="__main__":
    app.run( port=5555, debug=True)