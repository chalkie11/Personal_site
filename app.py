from flask import Flask, render_template

app = Flask(__name__)

PROFILE = {
    "name": "Alex Chalk",
    "tagline": "Data science and cyber security",
    "about": "I work with data and security.",
    "projects": [
        {"title": "Test", "text": "In progress."},
    ],
    "links": [
        {"label": "LinkedIn", "url": "https://www.linkedin.com/in/alexchalk1/"},
        {"label": "GitHub", "url": "https://github.com/chalkie11"},
    ],
    "personal_stuff": [
            {"label": "Travel Map", "url": "https://umap.openstreetmap.fr/en/map/travels_1380613?scaleControl=false&miniMap=false&scrollWheelZoom=true&zoomControl=true&editMode=disabled&moreControl=true&searchControl=null&tilelayersControl=null&embedControl=null&datalayersControl=true&onLoadPanel=none&captionBar=false&captionMenus=true#2.32/32.389020/-67.624919"},
            {"label": "Sailing Blog", "url": "https://www.polarsteps.com/notaurius"},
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
