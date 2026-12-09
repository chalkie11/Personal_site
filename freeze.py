"""Render the Flask app to static files in dist/."""
import shutil
from pathlib import Path

from app import app

dist = Path("dist")
shutil.rmtree(dist, ignore_errors=True)
shutil.copytree("static", dist / "static")
shutil.copy("_headers", dist / "_headers")

client = app.test_client()
for route, filename in {"/": "index.html", "/404.html": "404.html"}.items():
    response = client.get(route)
    assert response.status_code == 200, f"{route}: {response.status_code}"
    (dist / filename).write_bytes(response.data)

print("Built dist/")
