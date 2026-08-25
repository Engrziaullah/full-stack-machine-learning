from flask import Flask


app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, everyone! This is my first Flask program."

app.route('/zia')
def hellozia():
    return "Hello, zia How are you? "


if __name__ == '__main__':
    app.run(host="0.0.0.0",port=400,debug=True)