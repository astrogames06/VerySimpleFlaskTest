from flask import *
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/secret", methods=["POST"])
def secret():
    data = request.json
    msg = data.get("msg", "MSG BLANK")

    print(msg)

    return "You are an idiot"


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 8080)), debug=True)