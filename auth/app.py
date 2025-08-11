from flask import Flask, render_template, redirect, request, url_for, session, send_from_directory

from flask_sqlalchemy import SQLAlchemy
from templates.models import db, StudentModel
import bcrypt


app = Flask(__name__)
app.secret_key = 'supersecretkey'


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
# db = SQLAlchemy(app)  

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)

    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))


@app.route('/')
def home():
    return redirect('/register')


@app.before_request
def create_table():
    db.create_all()



@app.route('/create', methods =['GET', 'POST'])
def create():
    if request.method == 'GET':
        return render_template('create.html')

    if request.method == 'POST':
        hobby = request.form.getlist('hobbies')
        hobbies = ",".join(hobby)

        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        password = request.form['password']
        gender = request.form['gender']
        country = request.form['country']

        students = StudentModel(
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password,
            gender=gender,
            hobbies=hobbies,
            country=country
        )
        db.session.add(students)
        db.session.commit()
        return redirect('/table')

@app.route('/table')
def table_list():
    students = StudentModel.query.all()
    return render_template('table.html', students=students)

# ----------    Delete    -------------
@app.route('/delete/<int:id>', methods=['GET'])
def delete_student(id):
    student = StudentModel.query.get(id)
    if student:
        db.session.delete(student)
        db.session.commit()
    return redirect('/table')


#  ------------   Update   --------------

@app.route('/<int:id>/edit', methods=['GET', 'POST'])
def update(id):
    student = StudentModel.query.filter_by(id=id).first()
    if request.method == 'POST':
        if student:
            hobby = request.form.getlist('hobbies')
            student.first_name = request.form['first_name']
            student.last_name = request.form['last_name']
            student.email = request.form['email']
            
            student.gender = request.form['gender']
            student.hobbies = ",".join(hobby)
            student.country = request.form['country']

            db.session.commit()  
            return redirect('/table')
        return f"Student with id = {id} does not exist"
    return render_template('update.html', student=student)



@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        hashed_password= bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        if User.query.filter_by(email=email).first():
            return "User already exists."
        
        new_user = User(name=name, email=email, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['user_name'] = user.name
            session['user_email'] = user.email
            return redirect(url_for('dash'))
        else:
            return "Invalid Email or password"
    return render_template('login.html')

@app.route('/dash')
def dash():
    if 'user_id' in session:
        return render_template('dash.html', name=session['user_name'], email=session['user_email'])

    else:
        return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session.pop('user_id', None)  
    session.pop('user_name', None)  
    session.pop('user_email', None)  
    return redirect(url_for('login'))


@app.route('/forms')
def form():
    return render_template('form.html', name=session['user_name'], email=session['user_email'])



if __name__ == '__main__':
    app.run(debug=True)