from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)
con = mysql.connector.connect(user="root", password="Ayush@2004", database="authenticationsqlform")
cur = con.cursor()

@app.route('/login')
def data():
    uname = request.args.get("uname")
    pwd = request.args.get("pwd")
    query = "SELECT * from users where username = %s AND password = %s"
    cur.execute(query,(uname,pwd))
    Result = cur.fetchone()
    if Result:
        output = f"""<h1> Login Successfull </h1>
        <p> 
        Username : {uname} <br>
        Password : {pwd}
        </p>"""
        return output
    else :
        output = f"<h1> Invalid Credentials </h1>"
        return output

@app.route('/')
def display():
    output = render_template("AuthenticationSQLform.html")
    return output

app.run()