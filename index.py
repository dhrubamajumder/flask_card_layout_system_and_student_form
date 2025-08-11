








# from flask import Flask, render_template, request, redirect, url_for, session
# from flask_sqlalchemy import SQLAlchemy
# import bcrypt

# app = Flask(__name__)
# app.secret_key = 'your_secret_key'  # for session handling

# # Database setup
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# db = SQLAlchemy(app)

# # User model
# class User(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(120), unique=True, nullable=False)
#     password = db.Column(db.String(200), nullable=False)

#     def check_password(self, password):
#         return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))

# # Home route
# @app.route('/')
# def home():
#     return redirect('/login')

# # Register
# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         name = request.form['name']
#         email = request.form['email']
#         password = request.form['password']

#         # Hash the password
#         hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

#         # Check if user already exists
#         if User.query.filter_by(email=email).first():
#             return "User already exists. Try logging in."

#         # Create and save user
#         new_user = User(name=name, email=email, password=hashed_password)
#         db.session.add(new_user)
#         db.session.commit()
#         return redirect(url_for('login'))

#     return render_template('register.html')

# # Login
# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         email = request.form['email']
#         password = request.form['password']

#         user = User.query.filter_by(email=email).first()

#         if user and user.check_password(password):
#             session['user_id'] = user.id
#             session['user_name'] = user.name
#             return redirect(url_for('dashboard'))
#         else:
#             return "Invalid email or password."

#     return render_template('login.html')

# # Dashboard (protected route)
# @app.route('/dashboard')
# def dashboard():
#     if 'user_id' in session:
#         return render_template('dash.html', name=session['user_name'])
#     else:
#         return redirect(url_for('login'))

# # Logout
# @app.route('/logout')
# def logout():
#     session.clear()
#     return redirect(url_for('login'))

# # Initialize database
# with app.app_context():
#     db.create_all()

# if __name__ == '__main__':
#     app.run(debug=True)








# from flask import Flask, render_template, redirect, url_for, session, request
# from flask_sqlalchemy import SQLAlchemy
# import bcrypt

# app = Flask(__name__)
# app.secret_key='your_secret_key'


# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# db = SQLAlchemy(app)

# class User(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(50), unique=True)
#     password = db.Column(db.String(50), nullable=False)

#     def check_password(self, password):
#         return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))
    
# @app.route('/')
# def home():
#     return redirect('/login')

# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         name = request.form['name']
#         email = request.form['email']
#         password = request.form['password']

#         hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

#         if User.query.filter_by(email=email).first():
#             return "User already exists. Try loging ."
        
#         new_user = User(name=name, email=email, password=hashed_password)
#         db.session.add(new_user)
#         db.session.commit()
#         return redirect(url_for('login'))
#     return render_template('register.html')

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         email = request.form['email']
#         password = request.form['password']

#         user = User.query.filter_by(email=email).first()
#         if user and user.check_password(password):
#             session['user_id'] = user.id
#             session['user_name'] = user.name
#             return redirect(url_for('dash'))
#         else:
#             return "Invalid email or password"
        
#     return render_template('login.html')

# @app.route('/dash')
# def dash():
#     if 'user_id' in session:
#         return render_template('dash.html', name = session['user_name'])
#     else:
#         return redirect('login')
    
# @app.route('/logout')
# def logout():
#     session.clear()
#     return redirect(url_for('login'))

# with app.app_context():
#     db.create_all()

# if __name__ == '__main__':
#     app.run(debug=True)






