from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def city():
    city = ["Jaipur", "Mumabai", "Patna", "Vadodara", "Chandigarh", "Indore"]
    return render_template("cities.html", city = city)

app.run()