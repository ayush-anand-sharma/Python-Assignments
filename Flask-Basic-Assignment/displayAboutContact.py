from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "This is The Home page"

@app.route('/about')
def about():
    return "This is The About Of The User"

@app.route('/contact')
def contact():
    return "This is The Contact Of The User"

app.run()