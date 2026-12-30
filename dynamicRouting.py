from flask import Flask, render_template

app = Flask('/dyna')

@app.route('/<name>/<age>')
def age(name,age):
    username = name
    userage = age
    return render_template("dynamicRouting.html", username =name, userage = age)

app.run()