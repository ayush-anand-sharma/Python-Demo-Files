from flask import Flask
app = Flask(__name__)

@app.route('/<name>')
def name(name):
    return f"<h1> My name is {name} </h1>"

@app.route('/<name>/<int:m1>/<int:m2>/<int:m3>/<int:m4>')
def marks(name,m1,m2,m3,m4):
    output = m1+m2+m3+m4
    return f"<h1>My name is {name} and my total marks are {output} </h1>"

app.run()