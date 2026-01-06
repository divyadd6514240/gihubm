from flask import Flask,request,render_template,url_for,redirect,session,flash
from flask_mysqldb import MySQL
from flask_mail import Mail, Message
import random

app=Flask(__name__)
app.secret_key='supersecretkey'

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] ='Divya@8888'
app.config['MYSQL_DB'] = 'kart'

m= MySQL(app) 


app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'divyadd6514240@gmail.com'
app.config['MAIL_PASSWORD'] = 'tporjtmgrbzkrbjo'

mail = Mail(app)


@app.route('/') 
def main():
    return render_template('kart.html')

@app.route('/ad')
def add():
    if 'user' not in session:
        return redirect(url_for('loginmain'))
    return render_template('order.html')


@app.route('/log', methods=['GET','POST'])
def loginmain():
    if request.method == 'POST':
        get_email = request.form.get('email')
        ph = request.form.get('pass')
        cursor = m.connection.cursor()
        cursor.execute("SELECT * FROM register WHERE email = %s AND ph = %s", (get_email, ph))
        data = cursor.fetchone()
        cursor.close()
        if data:
            session['user'] = get_email
            return render_template('order.html')
        else:
            
            return render_template('logoutlogin.html')

    return render_template('logoutlogin.html')





@app.route("/add",methods=["GET","POST"])
def register():
    if request.method=="POST":
        username=request.form.get("User")
        email=request.form.get("email")
        ph=request.form.get("ph")

        msg = Message('subject', sender=app.config['MAIL_USERNAME'] , recipients=[email])
        a=random.randint(1000,9999)
        msg.body = f'your otp {a}'
        mail.send(msg)
    
        cursor = m.connection.cursor()
        cursor.execute("INSERT INTO register(name,email,ph,otp) VALUES (%s, %s,%s,%s)", (username,email,ph,a))
        m.connection.commit()
        cursor.close()
        return redirect('login')
    return render_template("kartreg.html")



@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        get_email = request.form.get('email')
        get_otp = request.form.get('otp')
        cursor = m.connection.cursor()
        cursor.execute("SELECT otp FROM register WHERE email = %s", (get_email,))
        data = cursor.fetchone()
        m.connection.commit()
        cursor.close()

        if data and get_otp == data[0]:
             session['user'] = get_email
             return redirect(url_for('main')) 

    return render_template('loginkart.html')


@app.route('/logout')
def log():
    session.clear()
    
    return redirect(url_for('loginmain'))



if __name__=='__main__':
    app.run(debug=True)