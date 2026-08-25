from flask import Flask, render_template

app = Flask (__name__)

@app.route('/')
def hello():
    return "this is my third program"

@app.route('/<uname>')
def helloname(uname):
    return render_template('msg.html', name=uname)

app.run(debug=True) 