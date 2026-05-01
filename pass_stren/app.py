from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# Load common passwords
try:
    with open("passwords.txt", "r") as f:
        common_passwords = set(p.strip() for p in f.readlines())
except:
    common_passwords = set()


def analyze_password(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    # Complexity checks
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include numbers")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special characters")

    # Common password check
    if password.lower() in common_passwords:
        feedback.append("This is a commonly used password!")
        score = 0

    # Strength rating
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check_password():
    data = request.get_json()
    password = data.get("password", "")

    strength, feedback = analyze_password(password)

    return jsonify({
        "strength": strength,
        "feedback": feedback
    })


# 🔥 VERY IMPORTANT PART
if __name__ == "__main__":
    print("App is starting...")
    app.run(debug=True)