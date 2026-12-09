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
            {"label": "Sailing Blog",
                "text": "A diary of our longer trips on Notaurius. Shorter trips are <a href='https://dashboard.seapeopleapp.com/@Notaurius' target='_blank' rel='noopener noreferrer'>here.</a>",
                "url": "https://www.polarsteps.com/notaurius"},
             {"label": "Strava",
                "text": "Also, <a href='https://www.parkrun.org.uk/parkrunner/7544540/' target='_blank' rel='noopener noreferrer'>Parkruns</a>.",
                "url": "https://www.strava.com/athletes/179505435"},
            {"label": "Travel Map",
                "text": "I try to keep a log of places I've travelled.",
                "url": "https://umap.openstreetmap.fr/en/map/travels_1380613?scaleControl=false&miniMap=false&scrollWheelZoom=true&zoomControl=true&editMode=disabled&moreControl=true&searchControl=null&tilelayersControl=null&embedControl=null&datalayersControl=true&onLoadPanel=none&captionBar=false&captionMenus=true#2.32/32.389020/-67.624919"},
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
