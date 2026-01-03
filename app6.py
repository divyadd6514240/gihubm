from flask import Flask,render_template,request,redirect,session,url_for,flash
from flask_sqlalchemy import SQLAlchemy 
from werkzeug.security import generate_password_hash,check_password_hash

app=Flask(__name__)
app.secret_key='supersecretkey'

app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///app6.db'
db=SQLAlchemy(app)

class User1(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(150),
                       unique=True,nullable=False)
    password=db.Column(db.String(200),
                       nullable=False)

class task(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(200),nullable=False)
    completed=db.Column(db.Boolean,default=False)



@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        get_id=request.form.get('id')
        get_username=request.form.get('User')
        get_password= generate_password_hash(request.form.get('pass'))
        if User1.query.filter_by(username=get_username).first():
            flash('username already exists')
            return redirect('/register')
        new_user=User1(username=get_username,password=get_password)
        db.session.add(new_user)
        db.session.commit()
        flash('user register sucessfully please login')
        return redirect('/login')
    return render_template('reg3.html')








@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        get_username = request.form['User']
        get_password = request.form['pass']  
        user = User1.query.filter_by(username=get_username).first()
        if user and check_password_hash(user.password, get_password):
            session['user_id'] = user.id
            session['username'] = user.username
            flash("Login successful!", "success")
            return redirect('/display')
        else:
            flash("Invalid credentials", "danger")
    return render_template('login2.html')

@app.route('/display')
def display():
    if 'user_id' not in session:
        return redirect('/login')
    data=task.query.all()
    
    return render_template('task1.html',a=data)



@app.route('/add',methods=["POST"])
def add_task():
    if 'user_id' not in session:
        return redirect('/login')
    get_title=request.form.get('title')
    new_task=task(title=get_title,completed=False)
    db.session.add(new_task)
    db.session.commit()
    flash('Task added sucess')
    return redirect(url_for('display'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/update,<int:id>')
def update(id):
    a=task.query.get(id)
    a.completed=True
    db.session.commit()
    return redirect(url_for('display'))

@app.route('/delete,<int:id>')
def delete(id):
    a=task.query.get(id)
    db.session.delete(a)
    db.session.commit()
    return redirect(url_for('display'))
    

if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)


    
        