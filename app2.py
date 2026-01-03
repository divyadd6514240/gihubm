from flask import Flask,request,render_template,url_for,redirect
import sqlite3

app=Flask(__name__)


DATABASE='database1.db'

connection=sqlite3.connect(DATABASE)
print("DATABASE CONNECTED...")


def create_table():
    con=connection.cursor()
    con.execute(
       """
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    email TEXT UNIQUE)
"""
    )
    connection.commit()
    connection.close()

@app.route("/add",methods=["GET","POST"])
def add():
    if request.method=="POST":
        get_user=request.form.get("User")
        get_age=request.form.get("age")
        get_email=request.form.get("email")

        connection=sqlite3.connect(DATABASE)
        con=connection.cursor()
        con.execute(
           'INSERT INTO users (name,age,email) VALUES (?,?,?)', (get_user,get_age,get_email))
        connection.commit()
        connection.close()
        return render_template("dash.html")
    
    return render_template("reg.html")

@app.route("/update/<int:id>",methods=["GET","POST"])
def update(id):
    if request.method=="POST":
            name=request.form.get("User")
            email=request.form.get("email")
            id=request.form.get('id')
            
            connection=sqlite3.connect(DATABASE)
            con=connection.cursor()
            con.execute(
                 'update users SET name=?, email=? where id=?',(name,email,id))
            connection.commit()
            connection.close()
            return render_template('dash.html')
    else:
         connection=sqlite3.connect(DATABASE)
         con=connection.cursor()
         con.execute(
              'select*from users where id=?',(id,))
         data=con.fetchone()
         connection.close()
         return render_template("update.html",get_data=data)



@app.route("/delete/<int:id>", methods=["POST", "GET"])
def delete(id):
    connection = sqlite3.connect(DATABASE)
    con = connection.cursor()
    con.execute("DELETE FROM users WHERE id=?", (id,))
    connection.commit()
    connection.close()
    return render_template('dash.html')
    

@app.route('/dash',methods=["GET","POST"])
def dash():
     connection=sqlite3.connect(DATABASE)
     con=connection.cursor()
     con.execute(
     'select*from users ')
     data=con.fetchall()
     connection.close()
     return render_template("dash.html",get_data=data)
     

     

if __name__=="__main__":
    create_table()
    app.run(debug=True)