import os
import hashlib
from datetime import datetime
from flask import Flask, request, render_template_string

app = Flask(__name__)

DATA_DIR = "/app/data"
HISTORY_FILE = os.path.join(DATA_DIR, "history.txt")

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 500px; margin: 50px auto; padding: 20px; background: #fff5f7; }
        h1 { color: #d6336c; }
        input { width: 100%; padding: 10px; margin: 8px 0; box-sizing: border-box; }
        button { background: #d6336c; color: white; border: none; padding: 12px; width: 100%; cursor: pointer; font-size: 16px; }
        .result { margin-top: 20px; padding: 15px; background: white; border-left: 4px solid #d6336c; }
        .history { margin-top: 25px; background: white; padding: 15px; }
    </style>
</head>
<body>
    <h1>Love Calculator</h1>
    <form method="POST">
        <input type="text" name="name1" placeholder="First person's name" required>
        <input type="text" name="name2" placeholder="Second person's name" required>
        <button type="submit">Calculate Compatibility</button>
    </form>

    {% if score is not none %}
    <div class="result">
        <strong>{{ name1 }} &amp; {{ name2 }}:</strong> {{ score }}% match!
    </div>
    {% endif %}

    <div class="history">
        <h3>Saved History (Persistent Volume)</h3>
        {% if history %}
            <ul>
            {% for line in history %}
                <li>{{ line }}</li>
            {% endfor %}
            </ul>
        {% else %}
            <p>No calculations saved yet.</p>
        {% endif %}
    </div>
</body>
</html>
"""

def calculate_score(name1, name2):
    combined = "".join(sorted([name1.strip().lower(), name2.strip().lower()]))
    digest = hashlib.sha256(combined.encode()).hexdigest()
    return (int(digest, 16) % 51) + 50

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines() if line.strip()]

def save_history(entry):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(entry + "\n")

@app.route("/", methods=["GET", "POST"])
def index():
    score = None
    name1 = ""
    name2 = ""
    if request.method == "POST":
        name1 = request.form.get("name1", "").strip()
        name2 = request.form.get("name2", "").strip()
        if name1 and name2:
            score = calculate_score(name1, name2)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
            save_history(f"[{timestamp}] {name1} + {name2} = {score}%")
    return render_template_string(HTML_PAGE, score=score, name1=name1, name2=name2, history=load_history())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)