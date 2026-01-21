from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        voltage = float(request.form["voltage"])
        temperature = float(request.form["temperature"])
        delay = float(request.form["delay"])

        if voltage < 1.0 or temperature > 80 or delay > 10:
            result = "❌ Fault Detected"
        else:
            result = "✅ No Fault Detected"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
