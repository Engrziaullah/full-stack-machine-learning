from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Home Page Running"

@app.route('/formlogin', methods=['POST'])
def login():
    if request.method == 'POST':
        uname = request.form['uname']
        password = request.form['pass']
        if uname == "zia" and password == "123":
            return f"welcome {uname}"
        else:
            return "try again, this is wrong"
    return "Send POST request using a form"

app.run(debug=True)
