from flask import Flask, render_template

app = Flask(__name__)

def diskWidth(n, d):
    min = 40
    max = 96
    return min + (max - min) * (d - 1) / max(1, n - 1)
    
@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
