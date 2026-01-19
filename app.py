from flask import Flask, render_template, request
from analyzer import ServerLogAnalyzer

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    errors = None

    if request.method == "POST":
        file = request.files["logfile"]
        analyzer = ServerLogAnalyzer()

        result, errors = analyzer.analyze(file)

    return render_template("index.html", result=result, errors=errors)

if __name__ == "__main__":
    app.run(debug=True)
