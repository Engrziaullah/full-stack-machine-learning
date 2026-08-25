from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, everyone! This is my first Flask program."

 
app.run(debug=True)
