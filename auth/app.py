from flask import Flask, render_template, redirect, request, url_for, session, send_from_directory, flash
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import SubmitField
from wtforms import StringField, TextAreaField
from wtforms.validators import DataRequired
from functools import wraps

from flask_uploads import UploadSet, IMAGES, configure_uploads
from flask_wtf import FlaskForm
from flask_sqlalchemy import SQLAlchemy
from templates.models import db, StudentModel, Tweet
import bcrypt
import os

app = Flask(__name__) 
app.secret_key = 'supersecretkey'

app.config['UPLOADED_PHOTOS_DEST'] = 'static/uploads'
photos = UploadSet('photos', IMAGES)
configure_uploads(app, photos)

uploaded_files = []

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
# db = SQLAlchemy(app)  

class UploadForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired()])
    comment = TextAreaField("Comment", validators=[DataRequired()])
    photo = FileField(
        validators=[
            FileAllowed(photos, 'Only images are allowed'),
            FileRequired('File field should not be empty')
        ]
    )
    submit = SubmitField('Upload')

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)

    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))

#  ----------   Login Required   ------------------------------------
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash("You must be logged in to access this page.", "danger")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


@app.route('/')
def home():
    return redirect('/register')


#-------------   Image Uploded  ------------------------------------

@app.route('/uploads/<filename>')
def get_file(filename):
    return send_from_directory(app.config['UPLOADED_PHOTOS_DEST'], filename)



@app.route('/image', methods=['GET', 'POST'])
@login_required
def upload_image():
    form = UploadForm()
    if form.validate_on_submit():
        filename = photos.save(form.photo.data)
        
        tweet = Tweet(title=form.title.data, comment=form.comment.data, filename=filename)
        db.session.add(tweet)
        db.session.commit()
        return redirect(url_for('tweet_list'))
    return render_template('index.html', form=form)
    

@app.route('/tweets')
def tweet_list():
    tweets = Tweet.query.all()
    return render_template('upload.html', files=tweets)

# ----------- Delete  ----------

@app.route('/delete/<filename>', methods=['POST', 'GET'])
@login_required
def delete_file(filename):
    tweet = Tweet.query.filter_by(filename=filename).first()
    if tweet:
        file_path = os.path.join(app.config['UPLOADED_PHOTOS_DEST'], filename)
        if os.path.exists(file_path):
            os.remove(file_path)
        db.session.delete(tweet)
        db.session.commit()
    return redirect(url_for('tweet_list'))

# -------- Update  ----------


@app.route('/update/<filename>', methods=['GET', 'POST'])
@login_required
def update_file(filename):
    form = UploadForm()
    
    tweet = Tweet.query.filter_by(filename=filename).first()
    if not tweet:
        return "File not found", 404

    if request.method == 'GET':
        form.title.data = tweet.title
        form.comment.data = tweet.comment

    if form.validate_on_submit():
        tweet.title = form.title.data
        tweet.comment = form.comment.data

        if form.photo.data:
            old_path = os.path.join(app.config['UPLOADED_PHOTOS_DEST'], filename)
            if os.path.exists(old_path):
                os.remove(old_path)
            new_filename = photos.save(form.photo.data)
            tweet.filename = new_filename

        db.session.commit()
        return redirect(url_for('tweet_list'))

    return render_template('update_card.html', form=form, filename=tweet.filename)


#  -------------------------------------------------------------------------------------
#  -------------------------   Form table  ---------------------------------------------
#  -------------------------------------------------------------------------------------

@app.before_request
def create_table():
    db.create_all()

# ---------------------    Create   ------------------------
@app.route('/create', methods =['GET', 'POST'])
@login_required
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


#  ------------- Register  -------------------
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

#  ------------    Login    ------------------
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


@app.route('/index')
def index_image():
    return render_template('index.html')



if __name__ == '__main__':
    app.run(debug=True)