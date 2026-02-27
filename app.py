from flask import Flask, jsonify, request, render_template, redirect, url_for

app = Flask(__name__)


@app.route("/", methods=["GET"])
def login_page():
    return render_template("login.html")



@app.route("/signup", methods=["GET"])
def signup_page():
    return render_template("signup.html")



@app.route("/signup", methods=["POST"])
def create_user():
    username = request.form.get("username")
    password = request.form.get("password")

    
    print("New User:", username, password)

    return redirect(url_for("login_page"))



@app.route("/api/user", methods=["GET"])
def get_user():
    return jsonify({
        "greeting": "Hi",
        "name": "shonna"
    })


if __name__ == "__main__":
    app.run(debug=True, port=5005)