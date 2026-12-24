from flask import Flask, render_template

app = Flask(__name__)

@app.route('/<int:num>')
def checknum(num):
    num = num
    return render_template("evenOdd.html", num = num)

app.run()