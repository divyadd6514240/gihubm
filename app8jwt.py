import datetime
import jwt
secret_key='mysecrectkey'
payload={
    "username":'divya',
    "role":'admin',
    "exp":datetime.datetime.utcnow()+datetime.timedelta(minutes=10)
}

token=jwt.encode(payload,secret_key,algorithm='HS256')
print(token)