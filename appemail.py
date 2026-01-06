
from flask import Flask, render_template, request, redirect ,url_for,flash,session
from werkzeug.security import generate_password_hash,check_password_hash
from flask_mail import Mail, Message
from flask_sqlalchemy import SQLAlchemy
import re
import random

app=Flask(__name__)


app.secret_key='supersecretkey'
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///mail.db'
db=SQLAlchemy(app)

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'divyadd6514240@gmail.com'



app.config['MAIL_PASSWORD'] = 'tporjtmgrbzkrbjo'

mail = Mail(app)


class reg(db.Model):
    id= db.Column(db.Integer, primary_key=True)
    Username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(200), nullable=False)
    otp = db.Column(db.Integer, nullable=True)



@app.route('/')
def index():
    return render_template('index.html')

@app.route('/display')
def display():
    data=reg.query.all()
    return render_template('maildisplay.html',a=data)


@app.route('/main', methods=['POST','GET'])
def mainlogin():
    if request.method=='POST':
        get_email=request.form.get('email')     
        get_password = request.form.get('pass')
        user = reg.query.filter_by(email=get_email).first()
        if user and check_password_hash(user.password, get_password) :
            session['email'] = user.email
            flash("Login successful!")
            return redirect('display')
        else:
            flash("Invalid credentials")
    return render_template('logoutlogin.html')


@app.route('/logout', methods=['GET','POST'])
def logout():
    session.clear()
    if request.method=='POST':
        get_email=request.form.get('email')     
        get_password = request.form.get('pass')
        user = reg.query.filter_by(email=get_email).first()
        if user and check_password_hash(user.password, get_password) :
            session['email'] = user.email
            flash("Login successful!")
            return redirect('display')
        else:
            flash("Invalid credentials")
    return render_template('logoutlogin.html')
   


@app.route('/delete,<int:id>')
def delete(id):
    a=reg.query.get(id)
    db.session.delete(a)
    db.session.commit()
    return redirect(url_for('display'))

@app.route('/reg',methods=['POST','GET'])
def register():
    if request.method=='POST':
        get_id=request.form.get('id')
        get_name=request.form.get('User')
        get_email=request.form.get('email')
        get_pass=generate_password_hash(request.form.get('pass'))
        
        msg = Message('subject', sender=app.config['MAIL_USERNAME'] , recipients=[get_email])
        a=random.randint(1000,9999)
        msg.body = f'your otp {a}'
        mail.send(msg)
        
        if reg.query.filter_by(email=get_email).first():
             flash('Email already registered')
             return redirect('/register')
        if reg.query.filter_by(Username=get_name).first():
            flash('username already exists')
            return redirect('/register')
        
        if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', get_email):
            user=reg(id=get_id,Username=get_name,email=get_email,password=get_pass,otp=a)
            db.session.add(user)
            db.session.commit()
            return redirect('/login')
        
        
    return render_template('regmail.html')


@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        get_email=request.form.get('email')     
        get_password = request.form.get('pass')
        get_otp=request.form.get('otp')
        user = reg.query.filter_by(email=get_email).first()
        if user and check_password_hash(user.password, get_password) and user.otp==get_otp:
            session['email'] = user.email
            
            flash("Login successful!")
            return redirect('/display')
        else:
            flash("Invalid credentials")
    return render_template('loginmail.html')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)


  
