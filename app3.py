# pip install flask_mysqldb

from flask import Flask,request,render_template
from flask_mysqldb import MySQL

app=Flask(__name__)



app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] ='Divya@8888'
app.config['MYSQL_DB'] = 'connect'

m= MySQL(app) 
 

@app.route("/add",methods=["GET","POST"])
def add():
    if request.method=="POST":
        username=request.form.get("User")
        age=request.form.get("age")
        email=request.form.get("email")

        cursor = m.connection.cursor()
        cursor.execute("INSERT INTO students(name,age,email) VALUES (%s, %s,%s)", (username,age,email))
        m.connection.commit()
        cursor.close()
        return "Data inserted successfully!"
    return render_template("reg.html")


@app.route('/add2',methods=["GET","POST"])
def add2():
    if request.method=="POST":
        id=request.form.get("id")
        ph_no=request.form.get("ph_no")
        roll_no=request.form.get("roll_no")
        cursor = m.connection.cursor()
        cursor.execute("INSERT INTO detail(id,ph_no,roll_no) VALUES (%s, %s,%s)", (id,ph_no,roll_no))
        m.connection.commit()
        cursor.close()
        return "Data inserted successfully!"
    return render_template("reg2.html")
    



if __name__=="__main__":
    app.run(debug=True)