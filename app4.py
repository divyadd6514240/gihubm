from flask import Flask,request,render_template,url_for,redirect
from flask_sqlalchemy import SQLAlchemy

app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]='sqlite:///user1.db'
db=SQLAlchemy(app)

class task(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String,nullable=False)
    completed=db.Column(db.Boolean,default=False)


@app.route('/create',methods=["GET",'POST'])
def create():
    if request.method=="POST":
        get_id=request.form.get('id')
        get_title=request.form.get('title')
        
        new_task=task(id=get_id,title=get_title)
        db.session.add(new_task)
        db.session.commit()
        return redirect(url_for('display'))
    return render_template('info.html')

@app.route('/display')
def display():
    a=task.query.all()
    return render_template('info.html',get_data=a)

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