# Flask Cheat Sheet

## Das Grundmuster

```python
from flask import Flask


app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hallo aus Python!</h1>"


if __name__ == "__main__":
    app.run(debug=True)
```

```text
Browser -> URL -> Flask-Route -> Python-Funktion -> Antwort
```

Starten:

```bash
python3 app.py
```

Danach im Browser: [http://127.0.0.1:5000](http://127.0.0.1:5000)

`debug=True` lädt gespeicherte Änderungen automatisch neu. Verwende diesen
Entwicklungsmodus nur lokal.

## Routen

```python
@app.route("/")
def home():
    return "Startseite"


@app.route("/info")
def info():
    return "Infoseite"
```

- eine Route verbindet eine URL mit der Funktion darunter
- jede Funktion braucht einen eigenen Namen
- neue Routen müssen oberhalb von `app.run(...)` stehen

Eine Route kann einen kurzen HTML-String direkt zurückgeben. Für längere
Seiten kannst du eine HTML-Datei verwenden.

## Eine lokale HTML-Datei anzeigen

Ein HTML-Template ist eine Vorlage für eine Webseite. Flask verwendet Jinja,
um aus der Vorlage das fertige HTML zu erzeugen.

Flask sucht HTML-Vorlagen automatisch in einem Ordner namens `templates`:

```text
mein-projekt/
├── app.py
└── templates/
    └── index.html
```

`app.py`:

```python
from flask import Flask, render_template


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
```

`templates/index.html`:

```html
<!doctype html>
<html lang="de">
    <head>
        <meta charset="UTF-8">
        <title>Meine Flask-Seite</title>
    </head>
    <body>
        <h1>Diese Seite liegt in einer HTML-Datei.</h1>
    </body>
</html>
```

Der Ordner muss genau `templates` heißen und neben `app.py` liegen.
[Flask-Dokumentation zu `render_template()`](https://flask.palletsprojects.com/en/stable/quickstart/#rendering-templates)

## Python-Daten an HTML übergeben

`app.py`:

```python
@app.route("/ideen")
def ideas():
    ideas = ["Spazieren", "Zeichnen", "Kochen"]
    return render_template("ideas.html", title="Meine Ideen", ideas=ideas)
```

`templates/ideas.html`:

```html
<h1>{{ title }}</h1>

<ul>
    {% for idea in ideas %}
        <li>{{ idea }}</li>
    {% endfor %}
</ul>
```

- `{{ title }}` zeigt einen einzelnen Wert
- `{% for ... %}` und `{% endfor %}` bilden eine Schleife im Template
- `title="Meine Ideen"` übergibt den Text an `{{ title }}` in der Vorlage

Mehr zur Schreibweise mit `{{ ... }}` findet ihr in der
[Jinja-Dokumentation zu Variablen](https://jinja.palletsprojects.com/en/stable/templates/#variables).

## JSON zurückgeben

- Gib ein Python-Dictionary aus der Route zurück.
- Flask wandelt es in JSON um und setzt den `Content-Type` auf `application/json`.

```python
@app.route("/api/status")
def status():
    return {"status": "bereit", "version": 1}
```

- Öffne [die JSON-Route](http://127.0.0.1:5000/api/status) im Browser, während dein Flask-Server läuft.
- In den Browser-Entwicklertools findest du den `Content-Type` unter **Netzwerk** bei den Antwort-Headern der Anfrage.
- In einer Python-Umgebung mit `requests` kannst du die Antwort wie gewohnt mit `response.json()` auslesen.

```python
import requests

response = requests.get("http://127.0.0.1:5000/api/status", timeout=10)
response.raise_for_status()
print(response.json())
```

## Veränderliche Routen

```python
@app.route("/hallo/<name>")
def greeting(name):
    return f"<h1>Hallo {name}!</h1>"
```

`/hallo/Ada` übergibt den String `"Ada"` an die Funktion.

## Links erzeugen

Direkt im HTML:

```html
<a href="/info">Zur Info-Seite</a>
```

In einer HTML-Vorlage kann Flask die URL aus dem Funktionsnamen erzeugen:

```html
<a href="{{ url_for('info') }}">Zur Info-Seite</a>
```

## Häufige Probleme

- `ModuleNotFoundError`: virtuelle Umgebung aktivieren und Flask installieren
- `TemplateNotFound`: Ordnername, Dateiname und Position von `templates`
  prüfen
- `404 Not Found`: Route und URL vergleichen
- alte Seite sichtbar: Datei speichern und Browser neu laden
- Server beenden: im Terminal `Ctrl + C` drücken
