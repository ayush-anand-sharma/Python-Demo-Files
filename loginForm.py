from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/login')
def login():
    data = {"Ayush":"a123", "Kanishak":"k123", "Harsh":"h123"}
    username = request.args.get("username")
    password = request.args.get("password")
    if username in data and data[username]==password :
        output = f"""<h1> Login Successfull </h1>
        <p> 
        Username : {username} <br>
        Password : {password}
        </p>"""
        return output
    else :
        output = f"<h1> Invalid Credentials </h1>"
        return output

@app.route('/')
def display():
    output = render_template("loginForm.html")
    return output

app.run()