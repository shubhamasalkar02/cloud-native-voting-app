from flask import Flask, request, redirect, render_template_string
import redis
import os

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True
)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Cloud Native Voting App</title>
</head>
<body>
    <h1>Cloud Native Voting Application</h1>
    <h2>Cast Your Vote</h2>

    <form action="/vote" method="POST">
        <button name="vote" value="Option A">Vote Option A</button>
        <button name="vote" value="Option B">Vote Option B</button>
    </form>

    <h2>Voting Results</h2>
    <p>Option A: {{ a }}</p>
    <p>Option B: {{ b }}</p>
</body>
</html>
"""

@app.route("/")
def home():
    a = redis_client.get("Option A") or 0
    b = redis_client.get("Option B") or 0

    return render_template_string(HTML, a=a, b=b)

@app.route("/vote", methods=["POST"])
def vote():
    choice = request.form.get("vote")

    if choice in ["Option A", "Option B"]:
        redis_client.incr(choice)

    return redirect("/")

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
