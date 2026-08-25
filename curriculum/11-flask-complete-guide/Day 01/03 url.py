from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, everyone! This is my first Flask program."

@app.route('/student')
def student():
    return "Welcome Students"

@app.route('/faculty')
def faculty():
    return "Welcome Faculty"

# Correct route for user
@app.route('/user/<name>')
def user(name):
    if name == 'student':
        return redirect(url_for('student'))

    if name == 'faculty':
        return redirect(url_for('faculty'))

    return "User not found"


app.run(debug=True)
