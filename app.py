from flask import Flask, render_template, request, redirect, url_for, session
import os
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static/uploads"
app.secret_key = "rasen_secret_key"


# ===============================
# PAGE D'ACCUEIL (HUB)
# ===============================
@app.route("/")
def index():
    return render_template("index.html")


# ===============================
# AUTHENTIFICATION
# ===============================
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        return redirect(url_for("login"))
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["user"] = request.form.get("username")
        return redirect(url_for("dashboard"))
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("index"))


# ===============================
# DASHBOARD
# ===============================
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html")


# ===============================
# CREATION & PUBLICATION
# ===============================
@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        return redirect(url_for("dashboard"))
    return render_template("create.html")


@app.route("/publier", methods=["GET", "POST"])
def publier():
    if request.method == "POST":
        return redirect(url_for("dashboard"))
    return render_template("publier.html")


# ===============================
# PAYMENT
# ===============================
@app.route("/payment")
def payment():
    return render_template("paiement.html")


# ===============================
# SECTIONS RASEN
# ===============================
@app.route("/immo")
def immo():
    import sqlite3
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM annonces ORDER BY id DESC")
    annonces = cursor.fetchall()

    conn.close()

    return render_template("immo.html", annonces=annonces)


@app.route("/academy")
def academy():
    return render_template("academy.html")


@app.route("/media")
def media():
    return render_template("media.html")

@app.route("/publier_immo", methods=["GET", "POST"])
def publier_immo():
    import sqlite3

    if request.method == "POST":
        titre = request.form["titre"]
        prix = request.form["prix"]
        description = request.form["description"]
        contact = request.form["contact"]

        image = request.files["image"]

        filename = None
        if image and image.filename != "":
            filename = secure_filename(image.filename)
            image.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO annonces (titre, prix, description, contact, image)
            VALUES (?, ?, ?, ?, ?)
        """, (titre, prix, description, contact, filename))

        conn.commit()
        conn.close()

        return redirect("/immo")

    return render_template("publier_immo.html")
# ===============================
# LANCEMENT
# ===============================
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
