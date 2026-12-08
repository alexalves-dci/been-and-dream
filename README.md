# Webseiten mit Flask

## heute

- verstehen, wie Python auf eine Anfrage aus dem Browser reagiert
- einen kleinen lokalen Webserver mit Flask starten
- URLs mit Python-Funktionen verbinden
- mit Python unterschiedliche HTML-Antworten erzeugen
- aus diesem Muster eine eigene kleine Webanwendung entwickeln

## Rückblick

- Funktionen führen Code aus und geben mit `return` ein Ergebnis zurück
- Dictionaries verbinden Schlüssel mit Werten
- Bedingungen können zwischen verschiedenen Ergebnissen entscheiden
- Schleifen können mehrere Einträge verarbeiten
- HTML beschreibt den Inhalt einer Webseite

## Was ist Flask?

- Flask ist eine Python-Bibliothek für Webanwendungen
- Flask startet einen Server auf unserem Computer

### Was ist eine Route?

- Eine Route legt fest, welche Python-Funktion auf eine Anfrage an einen bestimmten URL-Pfad antwortet.
- In `http://127.0.0.1:5000/ueber-mich` ist `/ueber-mich` der Pfad.
- Mit `@app.route("/ueber-mich")` meldest du die Funktion direkt darunter für diesen Pfad an.

Weitere Beispiele für diese Zuordnung findet ihr im [Flask-Quickstart zu Routen](https://flask.palletsprojects.com/en/stable/quickstart/#routing).

### Von der Anfrage zur Antwort

- Wenn du eine URL öffnest, sendet der Browser eine HTTP-Anfrage an den Server.
- Flask sucht die passende Route und ruft die zugehörige Python-Funktion auf.
- Flask macht aus ihrem Rückgabewert eine HTTP-Antwort, zum Beispiel mit HTML oder JSON.

```text
Browser → HTTP-Anfrage für /ueber-mich → Flask → about()
Browser ← HTTP-Antwort mit HTML       ← Flask ← Rückgabewert von about()
```

Ein Schaubild zeigt den Hin- und Rückweg zwischen Browser und Server. [Clients und Server bei MDN](https://developer.mozilla.org/de/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works#clients_und_server)

Heute verwenden wir nur den Entwicklungsserver auf dem eigenen Computer. Er
ist zum Lernen und Ausprobieren gedacht, nicht zum Veröffentlichen einer
fertigen Webseite.

## Vorbereitung

Im Ordner `python-server-lab`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Eine erste Route

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hallo aus Python!</h1>"
```

- `app = Flask(__name__)` erzeugt unsere Webanwendung
- `@app.route("/")` verbindet die Start-URL mit der Funktion darunter
- Flask ruft `home()` auf, wenn ein Browser diese URL anfragt
- der mit `return` zurückgegebene String wird im Browser als HTML angezeigt
- `__name__` darf für heute als notwendiger Teil des Flask-Grundgerüsts
  übernommen werden

## Mehrere und dynamische Routen

```python
@app.route("/ueber-mich")
def about():
    return "<h1>Über mich</h1>"


@app.route("/hallo/<name>")
def greeting(name):
    return f"<h1>Hallo {name}!</h1>"
```

- jede Route reagiert auf eine andere URL
- der Teil `<name>` ist veränderlich
- bei `/hallo/Ada` erhält die Funktion den Wert `"Ada"`
- Links wie `<a href="/ueber-mich">Über mich</a>` verbinden die Seiten

## Beispiel

Wir bauen einen kleinen Ideenfinder mit einer Startseite und einer dynamischen
Route:

```bash
python3 live/01-ideenfinder.py
```

Öffnet danach [http://127.0.0.1:5000](http://127.0.0.1:5000) im Browser.

Schaut gemeinsam:

- Welche URL gehört zu welcher Funktion?
- Wann wird `home()` ausgeführt?
- Wie gelangt die Stimmung aus der URL in die Funktion?
- An welcher Stelle entscheidet normales Python über den Inhalt der Seite?

Mit `Ctrl + C` beendet ihr den Server im Terminal.

## Projekt

Im Projekt übertragt ihr das gelernte Muster auf eure eigene Idee. Der Starter
enthält nur einen laufenden Server und eine Startseite. Thema, weitere Routen,
Python-Logik und Darstellung entwickelt ihr selbst.

Der Flask-Quickstart zeigt Beispiele für beide Antwortformate im Projekt. [HTML-Vorlagen rendern](https://flask.palletsprojects.com/en/stable/quickstart/#rendering-templates) · [JSON aus einer Route zurückgeben](https://flask.palletsprojects.com/en/stable/quickstart/#apis-with-json)

- [deutsche Aufgabe](./project/task-de.md)
- [English task](./project/task-en.md)
- [Flask-Cheat-Sheet](./CHEATSHEET-DE.md)


