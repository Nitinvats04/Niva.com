from flask import Flask, render_template, request, redirect, session
import sqlite3
import json

app = Flask(__name__)
app.secret_key = "niva_secret"

def get_products():
    with open("products.json") as f:
        return json.load(f)

@app.route("/")
def home():
    products = get_products()
    return render_template("index.html", products=products)

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        session["user"] = request.form["username"]
        return redirect("/")
    return render_template("login.html")

@app.route("/signup", methods=["GET","POST"])
def signup():
    if request.method == "POST":
        return redirect("/login")
    return render_template("signup.html")

@app.route("/cart")
def cart():
    return render_template("cart.html")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)