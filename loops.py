from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def favbikes():
    bike = ["FZ","PULSAR","GIXER","HAYABUSA","NINJA H2R","NINJA H2"]
    return render_template("loops.html", bike = bike)

app.run()