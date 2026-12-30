from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/add')
def add():
    n1 = int (request.args.get("n1"))
    n2 = int (request.args.get("n2"))
    n3 = n1 + n2
    output = f"<h1> The Adition OF { n1 } And { n2 } Is { n3 } </h1>"
    return output

@app.route('/')
def display():
    return render_template("addition.html")

app.run()