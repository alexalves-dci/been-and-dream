# Mini Web App Lab

## Ziel

Du entwickelst eine kleine Webanwendung zu einem eigenen Thema. Dabei
entscheidest du selbst, welche Seiten es gibt und was Python für die
Besucher:innen deiner Anwendung tun soll.

Es gibt kein fertiges Projekt, das du nur ergänzt. Der kleine Starter stellt
lediglich die Verbindung zwischen Browser und Python her.

## Start

Vom Ordner `python-server-lab` aus:

```bash
source .venv/bin/activate
python3 project/starter.py
```

Öffne danach [http://127.0.0.1:5000](http://127.0.0.1:5000) im Browser.
Die Startseite sollte erscheinen. Nach einer Änderung speicherst du die Datei
und lädst die Seite im Browser neu. Mit `Ctrl + C` beendest du den Server.

## 1. Entscheide dich für eine Idee

Schreibe vor dem Weiterbauen drei kurze Sätze als Kommentare in deine Datei:

```python
# Meine Webanwendung soll ...
# Besucher:innen können ...
# Python entscheidet oder verarbeitet dabei ...
```

Mögliche Richtungen:

- ein Ideen-, Film-, Essens- oder Aktivitätenfinder
- eine kleine Ausstellung zu einem eigenen Thema
- ein Glossar mit auswählbaren Begriffen
- eine Geschichte mit verschiedenen Wegen
- ein Generator für Komplimente, Figuren oder Challenges
- eine Sammlung mit zufälliger Empfehlung

Du kannst eine dieser Richtungen verwenden oder eine eigene Idee entwickeln.

## 2. Baue das Grundgerüst

Schreibe die beiden neuen Routen oberhalb des `if __name__ == "__main__":`-Blocks.

### Startseite verlinken

- Passe die Startseite an dein Thema an.
- Verlinke von dort mit `<a href="...">...</a>` auf die HTML-Route und die JSON-Route.

### Eine HTML-Datei anzeigen

- Lege den Ordner `project/templates/` neben `starter.py` an.
- Erstelle darin eine vollständige HTML-Datei mit `<!doctype html>`, `<html>`, `<head>` und `<body>`.
- Lege Python-Daten zu deinem Thema an, zum Beispiel ein Dictionary mit Informationen zu einem Ausstellungsstück.
- Importiere `render_template` aus `flask` in `starter.py`.
- Erstelle eine Route, die mit `render_template()` deine HTML-Datei lädt und ihr mindestens einen Wert aus den Python-Daten übergibt.
- Zeige den übergebenen Wert mit `{{ ... }}` in der HTML-Datei an.
- Beispiele findest du unter [Eine lokale HTML-Datei anzeigen](../CHEATSHEET-DE.md#eine-lokale-html-datei-anzeigen) und [Python-Daten an HTML übergeben](../CHEATSHEET-DE.md#python-daten-an-html-übergeben).

### Daten als JSON bereitstellen

- Erstelle eine weitere Route, zum Beispiel `/api/daten`.
- Gib dort ein Python-Dictionary zurück.
- Verwende mindestens einen Wert aus denselben Python-Daten wie für die HTML-Seite.
- Flask wandelt das zurückgegebene Dictionary in eine JSON-Antwort um.
- Öffne die JSON-Route im Browser und suche den Wert, der auch auf der HTML-Seite steht.
- Unter [JSON zurückgeben](../CHEATSHEET-DE.md#json-zurückgeben) findest du ein Beispiel für die Route und kannst nachschauen, wie du die Antwort mit `response.json()` liest.

## 3. Entwickle deine Anwendung weiter

Entscheide selbst, wodurch aus den einzelnen Seiten dein Projekt wird. Du
könntest zum Beispiel:

- eine dynamische Route wie `/figur/<name>` verwenden
- mehrere Entscheidungen miteinander verbinden
- mehr Inhalte in Listen oder Dictionaries sammeln
- auf jeder Seite eine verständliche Navigation anbieten
- Farben und einfache Styles ergänzen

Baue nicht alles. Wähle die Erweiterungen, die zu deiner Idee passen.

## Fertig, wenn

- der Flask-Server ohne Fehlermeldung startet
- die Startseite auf die HTML-Route und die JSON-Route verlinkt
- die HTML-Route eine vollständige Seite mit einem eingesetzten Python-Wert zeigt
- die JSON-Route gültiges JSON mit `Content-Type: application/json` liefert
- mindestens ein Wert aus denselben Python-Daten in beiden Antworten vorkommt
- Thema und Texte deine eigenen Entscheidungen zeigen
- eine andere Person deine Anwendung ausprobieren kann

## Wenn du weiterbauen willst

- erzeuge mehrere Links mit einer Schleife
- verwende einen veränderlichen Teil in einer Route
- reagiere auf unbekannte Werte mit einer eigenen Meldung
- lagere auch die Startseite in eine HTML-Datei aus
- informiere dich über Formulare und verarbeite eine Eingabe

<details>
<summary>Hinweis 1: Beide Routen verlinken</summary>

```html
<a href="/info">Zur Info-Seite</a>
<a href="/api/daten">Daten als JSON ansehen</a>
```

</details>

<details>
<summary>Hinweis 2: Ein veränderlicher Wert in der URL</summary>

```python
@app.route("/thema/<name>")
def show_topic(name):
    text = THEMEN.get(name, "Dieses Thema gibt es noch nicht.")
    return f"<h1>{text}</h1>"
```

</details>
