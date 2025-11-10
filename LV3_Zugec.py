from flask import Flask, redirect, url_for,  make_response
from requests import request
app = Flask("Prva aplikacija")
temperatura_lista = []

#1

@app.get('/')
def index():
    return 'Početna stranica'

@app.get('/login')
def login():
    return 'Stranica za prijavu'

#2

@app.post('/login')
def login_post():
    data = request.get_json()
    username = request.json.get ('username')
    password = request.json.get ('password')

    if username == "PURS" and password == '1234':
        return redirect(url_for('index')) 
    else:
        return redirect(url_for('login')) 

#3


# @app.post('/temperatura')
# def temperatura():
    
#     response = make_response()

#     if request.json.get('temperatura') is not None:
#         temperatura_lista.append(request.json.get('temperatura'))

#         response.data = 'Uspjšno postavljena temp.'
#         response.status_code = 201

#     else:
#         response.data = 'Neispravan ključ'
#         response._status_code = 404

#     return response

if __name__ == '__main__':
    app.run(host='192.168.83.105', port=80)