from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask import Flask, render_template, request, redirect, url_for

db = SQLAlchemy()
app = Flask(__name__)

def create_app():
    app.config["SECRET_KEY"] = "change-this-secret-key"

          # MySQL connection (PyMySQL driver)
    app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:12345@localhost:3306/educate_zone"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate = Migrate()
    migrate.init_app(app, db) 

    from models import User  # ensure models are imported

    # Create tables (simple approach; later use Flask-Migrate)
    with app.app_context():
        from models import User  # must import models before create_all
        db.create_all()

    return app

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # check email/password here...
        return redirect(url_for("success"))
    return render_template("login.html")

@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
