import os
from flask import Flask, render_template, request

app = Flask(
    __name__,
    template_folder=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "templates")),
    static_folder=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "static"))
)

weather_data = {
    "Chennai": {"temp": 36, "desc": "Rainy", "humidity": 70},
    "Coimbatore": {"temp": 30, "desc": "Cloudy", "humidity": 60},
    "Salem": {"temp": 32, "desc": "Hot", "humidity": 50},
    "Madurai": {"temp": 35, "desc": "Hot", "humidity": 45},
    "Ooty": {"temp": 22, "desc": "Cool", "humidity": 80},
    "London": {"temp": 15, "desc": "Foggy", "humidity": 85},
    "New York": {"temp": 20, "desc": "Sunny", "humidity": 60},
    "Sydney": {"temp": 25, "desc": "Windy", "humidity": 55},
    "Cairo": {"temp": 38, "desc": "Dry", "humidity": 30},
    "Tokyo": {"temp": 18, "desc": "Rainy", "humidity": 75},
    "Dubai": {"temp": 40, "desc": "Hot", "humidity": 20},
    "Paris": {"temp": 17, "desc": "Cloudy", "humidity": 65},
    "Berlin": {"temp": 16, "desc": "Cool", "humidity": 70},
    "Los Angeles": {"temp": 24, "desc": "Sunny", "humidity": 55},
    "Nairobi": {"temp": 27, "desc": "Warm", "humidity": 60},
    "Melbourne": {"temp": 19, "desc": "Windy", "humidity": 72}
}

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        city = request.form["city"]
        if city in weather_data:
            data = weather_data[city]
            return render_template("result.html",
                                   city=city,
                                   temp=data["temp"],
                                   desc=data["desc"],
                                   humidity=data["humidity"])
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
