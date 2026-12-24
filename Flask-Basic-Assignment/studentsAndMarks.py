from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def students():
    marks = {"Ayush":75, "Kanishak":80, "Harsh":39, "Sumit":20}
    return render_template("studentsAndMarks.html", marks = marks)

app.run()