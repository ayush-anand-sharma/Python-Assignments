from flask import Flask, render_template

app = Flask(__name__)

@app.route('/<int:num>')
def table(num):
    num = num
    return render_template("multiplicationTable.html", num = num)

app.run()