from flask import Flask

app = Flask(__name__)

@app.route('/')
def myapp():
    return "My name is Ayush"

@app.route('/v1')
def college():
    return "My college is DKNMU"

app.run()