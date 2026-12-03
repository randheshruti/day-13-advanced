from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

posts = [
    {
        "title": "Welcome to My Blog",
        "content": "This is my first blog post!"
    }
]

@app.route("/")
def home():
    return render_template("index.html", posts=posts)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")

        if username:
            session["username"] = username
            return redirect(url_for("home"))

    return render_template("login.html")

@app.route("/create", methods=["GET", "POST"])
def create_post():
    if not session.get("username"):
        return redirect(url_for("login"))

    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")

        if title and content:
            posts.append({
                "title": title,
                "content": content
            })

            return redirect(url_for("home"))

    return render_template("create_post.html")

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("home"))

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)