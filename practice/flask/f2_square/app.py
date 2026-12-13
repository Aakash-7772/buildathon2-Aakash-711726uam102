"""
🟡 MEDIUM · Exercise F2: Square of a number
Task: visiting /square/7 shows "7 × 7 = 49". Any number should work: /square/12 shows 144.

Run it (terminal in the practice/flask/f2_square folder):
    python app.py
Then open http://127.0.0.1:8000 .
"""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Home</h1><a href='/square/7'>Square of 7</a> | <a href='/cube/7'>Cube of 7</a>"


# TODO 1, 2 & 3: dynamic square route with link back home
@app.route("/square/<int:n>")
def square(n):
    return f"<h1>{n} × {n} = {n * n}</h1><a href='/'>Home</a>"


# TODO 4 (extra): dynamic cube route
@app.route("/cube/<int:n>")
def cube(n):
    return f"<h1>{n} × {n} × {n} = {n * n * n}</h1><a href='/'>Home</a>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)
