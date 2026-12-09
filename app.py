from flask import Flask, render_template

app = Flask(__name__)

# Edit your content here
PROFILE = {
    "name": "Alex Chalk",
    "tagline": "Data science and cyber security",
    "about": "I work with data and security, and use this site to learn new things.",
    "projects": [
        {"title": "Phishing URL classifier", "text": "In progress."},
    ],
    "links": [
        # {"label": "GitHub", "url": "https://github.com/your-username"},
    ],
}


@app.route("/")
def index():
    return render_template("index.html", **PROFILE)


@app.route("/404.html")
def not_found():
    return render_template("404.html", **PROFILE)


if __name__ == "__main__":
    app.run()
