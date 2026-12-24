from flask import Flask

app = Flask(__name__)

@app.route('/hello')
def hello():
    return "Hello"

@app.route('/hello/<name>')
def name(name):
    return f"Hello {name}"

app.run()