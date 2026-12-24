from flask import Flask, render_template

app = Flask(__name__)

@app.route('/profile/<name>/<course>')
def profile(name, course):
    username = name
    usercourse = course
    return render_template("profile.html", username = name, usercourse = course)

app.run()