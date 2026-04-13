from flask import Flask, request
from math import gcd

app = Flask(__name__)

def lcm(a, b):
    return a * b // gcd(a, b)

@app.route("/<path:email_slug>")
def compute_lcm(email_slug):
    x_str = request.args.get("x", "")
    y_str = request.args.get("y", "")

    try:
        x = int(x_str)
        y = int(y_str)
        if x <= 0 or y <= 0:
            return "NaN", 200, {"Content-Type": "text/plain"}
    except (ValueError, TypeError):
        return "NaN", 200, {"Content-Type": "text/plain"}

    result = lcm(x, y)
    return str(result), 200, {"Content-Type": "text/plain"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)