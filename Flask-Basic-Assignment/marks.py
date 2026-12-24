from flask import Flask, render_template

app = Flask(__name__)

@app.route('/<int:marks>')
def marks(marks):
    marks = marks
    return render_template("marks.html", marks = marks)

app.run()