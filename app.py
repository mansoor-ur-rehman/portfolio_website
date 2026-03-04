# ============================================================
# app.py - Main Flask Application
# Portfolio Website for Mansoor Ur Rehman
# BS Software Engineering - 5th Semester
# ============================================================

from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import os

# Create Flask app instance
app = Flask(__name__)

# Secret key for session management
app.secret_key = "mansoor_secret_key_2024"

# Database file name
DATABASE = "database.db"

# ============================================================
# DATABASE SETUP
# ============================================================
def init_db():
    """Create all database tables if they don't exist yet"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Table: users (for login system)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
    """)

    # Table: messages (contact form submissions)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Table: chatbot_logs (store chatbot interactions)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chatbot_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            asked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Add default admin user if not exists
    cursor.execute("SELECT * FROM users WHERE username = 'admin'")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                       ("admin", "admin123", "admin"))

    conn.commit()
    conn.close()
    print("Database ready!")

# ============================================================
# HELPER: Get DB connection
# ============================================================
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Access columns by name like dict
    return conn

# ============================================================
# PORTFOLIO ROUTES
# ============================================================

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/skills")
def skills():
    return render_template("skills.html")

@app.route("/products")
def products():
    return render_template("products.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        # INSERT into database
        conn = get_db()
        conn.execute("INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
                     (name, email, message))
        conn.commit()
        conn.close()

        flash("Message sent! I'll reply soon.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")

# ============================================================
# AUTH ROUTES
# ============================================================

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # SELECT to verify credentials
        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, password)
        ).fetchone()
        conn.close()

        if user:
            session["username"] = user["username"]
            session["role"] = user["role"]
            flash("Welcome, " + username + "!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Wrong username or password.", "error")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        flash("Please login first.", "error")
        return redirect(url_for("login"))

    conn = get_db()
    messages = conn.execute("SELECT * FROM messages ORDER BY created_at DESC").fetchall()
    conn.close()

    return render_template("dashboard.html", messages=messages)

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully.", "success")
    return redirect(url_for("login"))

# ============================================================
# CHATBOT ROUTE
# ============================================================

@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():
    answer = None
    question = None

    if request.method == "POST":
        question = request.form["question"].lower().strip()
        answer = get_chatbot_response(question)

        # Log in database
        conn = get_db()
        conn.execute("INSERT INTO chatbot_logs (question, answer) VALUES (?, ?)",
                     (question, answer))
        conn.commit()
        conn.close()

    return render_template("chatbot.html", question=question, answer=answer)


def get_chatbot_response(q):
    """Rule-based chatbot - simple if/else keyword matching"""
    if any(w in q for w in ["service", "offer", "provide", "do you"]):
        return "We offer Web Development, Mobile Apps, UI/UX Design, Database Solutions, and IT Consulting."
    elif any(w in q for w in ["timing", "hours", "open", "office time", "schedule"]):
        return "Our office is open Monday to Friday, 9 AM – 6 PM (PKT)."
    elif any(w in q for w in ["contact", "reach", "phone", "email", "number"]):
        return "Visit our Contact page or email us. We respond within 24 hours."
    elif any(w in q for w in ["price", "cost", "charge", "fee", "rate"]):
        return "Pricing depends on project requirements. Contact us for a free quote!"
    elif any(w in q for w in ["location", "address", "where", "based", "city"]):
        return "We are based in Pakistan and work with clients worldwide."
    elif any(w in q for w in ["team", "staff", "employee", "people", "who"]):
        return "Our team has skilled developers, designers, and project managers."
    elif any(w in q for w in ["hello", "hi", "hey", "greet", "good"]):
        return "Hello! Welcome to NexGen Solutions. How can I help you today?"
    elif any(w in q for w in ["thank", "thanks", "appreciate"]):
        return "You're welcome! Feel free to ask anything else."
    elif any(w in q for w in ["project", "portfolio", "work", "past"]):
        return "Check out our portfolio section to see our completed projects!"
    else:
        return "I'm not sure about that. You can ask about: services, office hours, contact info, pricing, location, or our team."


# ============================================================
# SOFTWARE HOUSE ROUTES
# ============================================================

@app.route("/softwarehouse")
def sh_home():
    return render_template("software_house_home.html")

@app.route("/softwarehouse/about")
def sh_about():
    return render_template("software_house_about.html")

@app.route("/softwarehouse/services")
def sh_services():
    return render_template("software_house_services.html")

@app.route("/softwarehouse/contact", methods=["GET", "POST"])
def sh_contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        conn = get_db()
        conn.execute("INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
                     (name, email, message))
        conn.commit()
        conn.close()

        flash("Thanks! We'll get back to you soon.", "success")
        return redirect(url_for("sh_contact"))

    return render_template("software_house_contact.html")


# ============================================================
# START APP
# ============================================================
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
