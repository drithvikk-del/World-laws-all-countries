from flask import Flask, render_template, request, redirect, url_for, session
import os

app = Flask(__name__)
app.secret_key = "world-laws-secret-2025"

# Simple user store (replace with a database in production)
USERS = {
    "admin": {"password": "laws2025", "name": "Admin User", "role": "Administrator", "joined": "March 2025"},
    "guest": {"password": "guest123", "name": "Guest User",  "role": "Viewer",        "joined": "March 2025"},
}

def logged_in():
    return "username" in session

# ── UNLOCK / LOGIN ──────────────────────────────────────────────────────────
@app.route("/", methods=["GET", "POST"])
def unlock():
    if logged_in():
        return redirect(url_for("index"))
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        user = USERS.get(username)
        if user and user["password"] == password:
            session["username"] = username
            session["name"]     = user["name"]
            session["role"]     = user["role"]
            session["joined"]   = user["joined"]
            return redirect(url_for("index"))
        error = "Invalid username or password."
    return render_template("unlock.html", error=error)

# ── MAIN APP ─────────────────────────────────────────────────────────────────
@app.route("/index")
def index():
    if not logged_in():
        return redirect(url_for("unlock"))
    return render_template("index.html", name=session.get("name"))

# ── PROFILE ──────────────────────────────────────────────────────────────────
@app.route("/profile")
def profile():
    if not logged_in():
        return redirect(url_for("unlock"))
    return render_template("profile.html",
        username = session.get("username"),
        name     = session.get("name"),
        role     = session.get("role"),
        joined   = session.get("joined"),
    )

# ── LOGOUT ───────────────────────────────────────────────────────────────────
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("unlock"))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
