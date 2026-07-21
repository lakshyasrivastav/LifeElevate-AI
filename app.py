from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import db
from models import User, Goal

app = Flask(__name__)

# -----------------------------
# Database Configuration
# -----------------------------
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lifeelevate.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "lifeelevate-secret-key"

db.init_app(app)

with app.app_context():
    db.create_all()

# -----------------------------
# Home
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")

# -----------------------------
# Register
# -----------------------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        hashed_password = generate_password_hash(password)

        # Check if email already exists
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "Email already exists."

        new_user = User(
            name=name,
            email=email,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")


# -----------------------------
# Login
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            session["user_id"] = user.id
            session["user_name"] = user.name

            return redirect(url_for("dashboard"))

        return "Invalid email or password."

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/journal")
def journal():
    return render_template("journal.html")


@app.route("/goal-planner", methods=["GET", "POST"])
def goal_planner():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        new_goal = Goal(
            title=request.form["title"],
            description=request.form["description"],
            deadline=request.form["deadline"],
            user_id=session["user_id"]
        )

        db.session.add(new_goal)
        db.session.commit()

        return redirect(url_for("goal_planner"))

    goals = Goal.query.filter_by(user_id=session["user_id"]).all()

    return render_template(
        "goal-planner.html",
        goals=goals
    )


@app.route("/analytics")
def analytics():
    return render_template("analytics.html")


@app.route("/ai-coach")
def ai_coach():
    return render_template("ai-coach.html")


@app.route("/lifestyle")
def lifestyle():
    return render_template("lifestyle.html")


@app.route("/development")
def development():
    return render_template("development.html")


@app.route("/creativity")
def creativity():
    return render_template("creativity.html")


@app.route("/profile")
def profile():
    return render_template("profile.html")


@app.route("/habit-tracker")
def habit_tracker():
    return render_template("habit-tracker.html")


if __name__ == "__main__":
    app.run(debug=True)