from flask import Flask,make_response,request,session
app=Flask(__name__)
@app.route('/demo')
def demo():
    response=make_response('hi')
    response.set_cookie('username','divya',max_age=60)
    
    return response

@app.route('/set_cookie')
def set_cookie():
    response=make_response('cookie has been set')
    response.set_cookie('user','anu',max_age=60)
    return response

@app.route('/get_cookie')
def get_cookie():
    username=request.cookies.get('user')
    if username:
        return f"hello,{username}"
    return 'no cookie found'


@app.route('/delete_cookie')
def delete_cookie():
    response=make_response('deleted cookie')
    response.delete_cookie('user')
    return response


app.secret_key='supersecretkey'

@app.route('/set_session')
def set_session():
    session['user']='divya'
    return 'session set for divya'

@app.route('/get_session')
def get_session():
    username=session.get('username')
    if username:
        return f'hello,{username}'
    return 'no session'

@app.route('/clear_session')
def clear_session():
    session.clear()
    return 'session cleared'



if __name__=="__main__":
    app.run(debug=True)