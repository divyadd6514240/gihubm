

from flask import Flask,render_template,request,redirect,jsonify

app=Flask(__name__)

users=[]
current_id=1

@app.route('/create',methods=['POST'])
def create():
    global current_id
    data=request.json

    user={'id':current_id,
        'name':data['name'],
        'email':data['email']}
    users.append(user)
    current_id+=1
    return jsonify(user)

@app.route('/get',methods=['GET'])
def get():
    return jsonify(users)

@app.route('/one/<int:id>',methods=['GET'])
def get_one(id):
    for user in users:
        if user['id']==id:
            return jsonify(user)
        return jsonify({'message':'not found'})
    

@app.route('/update/<int:id>',methods=["PUT"])
def update(id):
    data=request.json
    for user in users:
        if user['id']==id:
            user['name']=data.get('name'),
            user['email']=data.get('email')
            return jsonify(user)
        return jsonify({'message':'user not found'})
    

@app.route('/delete/<int:id>',methods=['DELETE'])
def delete(id):
    for user in users:
        if user['id']==id:
            users.remove(user)
            return jsonify({'message':'user deleted'})
        return jsonify({'message':'user not found'})



if __name__=='__main__':
    app.run(debug=True)

