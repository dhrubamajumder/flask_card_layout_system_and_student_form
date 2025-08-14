from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class StudentModel(db.Model):

    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(90))
    last_name = db.Column(db.String(90))
    email = db.Column(db.String(90))
    password = db.Column(db.String(90))
    gender = db.Column(db.String(90))
    hobbies = db.Column(db.String(100))
    country = db.Column(db.String(250))


    def __init__(self, first_name, last_name, email, password, gender, hobbies, country):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.gender = gender
        self.hobbies = hobbies
        self.country = country
        

        def __repr__(self):
            return f"{self.first_name}:{self.last_name}"
        
            


class Tweet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    comment = db.Column(db.Text, nullable=True)
    filename = db.Column(db.String(100), nullable=False)
