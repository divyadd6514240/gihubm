from flask import Flask,render_template,url_for,redirect,request

app = Flask(__name__)


@app.route('/h/<int:number>')
def home(number): 
    return  render_template('home.html',get_in=number)


@app.route('/contact/<float:number>')
def contact(number):
    a=['102','1003','10000','7463845']
    return render_template('contact.html',get_data=a,get_name=number)


@app.route('/about/<string:names>')
def about(names):
    return render_template('about.html',get_data=names)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/login/<path:file>')
def login(file):
    return render_template('login.html',filename=file)



@app.route('/marks')
def mark():
     get_M=int(request.args.get('M',56))
     get_S=int(request.args.get('S',67))
     get_E=int(request.args.get('E',78))
     get_H=int(request.args.get('H',57))
     get_G=int(request.args.get('G',87))
     get_A=int(request.args.get('A',57))         

     subjects={
         'Maths':get_M,
         'Science':get_S,
         'English':get_E,
         'History':get_H,
         'Geography':get_G,
         'Art':get_A
         }
     
     total = sum(subjects.values())          
     return render_template(
        "marks.html",
         get_sub=subjects,
         get_result=total      
      )



@app.route('/total')
def total():
     get_M=int(request.args.get('M',56))
     get_S=int(request.args.get('S',67))
     get_E=int(request.args.get('E',78))
     get_H=int(request.args.get('H',57))
     get_G=int(request.args.get('G',87))
     get_A=int(request.args.get('A',57))         

     subjects={
         'Maths':get_M,
         'Science':get_S,
         'English':get_E,
         'History':get_H,
         'Geography':get_G,
         'Art':get_A
         }
     
     total = sum(subjects.values())          
     return render_template(
        "total.html",
         get_sub=subjects,
         get_result=total      
      )



user_info=[]
@app.route('/user',methods=['GET','POST'])
def user():
    if request.method=="POST":
        user=request.form.get('User')
        password=request.form.get( 'pass')
        email=request.form.get('email')
        data=[user,password,email]
        if password[0].isupper() and  len(password)>8 and password[0].isalpha() and not password.isalnum():
          user_info.append(user)
          user_info.append(password)
          user_info.append(email)
          return render_template('dash.html',get_data=user_info)
        else:
          return('not valid')
        
    return render_template ('reg.html')




@app.route('/update' ,methods=["GET","POST"])
def update():
    if request.method=="POST":
        name=request.form.get("User")
        user_info[0]=name
        return render_template("dash.html",get_data=user_info)

    return render_template("update.html",name='divya')




@app.route('/delete', methods=["GET", "POST"])
def delete():
       
        user_info.clear()
        return render_template("dash.html", get_data=user_info)

    



@app.route('/su')
def summa():
    data=request.get_json('name')
    re=data['name']
    return re


if __name__ == '__main__':
    app.run(debug=True)

