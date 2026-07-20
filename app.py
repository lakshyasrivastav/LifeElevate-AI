from flask import Flask, render_template

app = Flask(__name__)

# ---------------- HOME ----------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- PAGES ----------------

@app.route("/lifestyle")
def lifestyle():
    return render_template("lifestyle.html")


@app.route("/development")
def development():
    return render_template("development.html")


@app.route("/creativity")
def creativity():
    return render_template("creativity.html")


@app.route("/ai-coach")
def ai_coach():
    return render_template("ai-coach.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/journal")
def journal():
    return render_template("journal.html")


@app.route("/goal-planner")
def goal_planner():
    return render_template("goal-planner.html")


@app.route("/habit-tracker")
def habit_tracker():
    return render_template("habit-tracker.html")


@app.route("/analytics")
def analytics():
    return render_template("analytics.html")


@app.route("/profile")
def profile():
    return render_template("profile.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


if __name__ == "__main__":
    app.run(debug=True)