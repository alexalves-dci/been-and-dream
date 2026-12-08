from flask import Flask


# 1. Dieses Objekt ist unsere Webanwendung.
app = Flask(__name__)

IDEEN = {
    "aktiv": "Gehe zehn Minuten spazieren und entdecke einen neuen Weg.",
    "kreativ": "Erfinde eine Figur und schreibe drei Sätze über sie.",
    "ruhig": "Mach dir ein Getränk und höre einen Lieblingssong.",
}


# 2. Eine Route verbindet eine URL mit der Funktion direkt darunter.
# "/" ist die Startseite: http://127.0.0.1:5000/
@app.route("/")
def home():
    # 3. Der Rückgabewert wird zur Antwort für den Browser.
    # Der Browser erkennt die HTML-Tags und stellt sie als Webseite dar.
    return """
        <h1>Was möchtest du gerade?</h1>
        <p><a href="/idee/aktiv">Etwas Aktives</a></p>
        <p><a href="/idee/kreativ">Etwas Kreatives</a></p>
        <p><a href="/idee/ruhig">Etwas Ruhiges</a></p>
    """


# 4. <stimmung> ist ein veränderlicher Teil der URL.
# Bei /idee/kreativ bekommt die Funktion den String "kreativ".
@app.route("/idee/<stimmung>")
def show_idea(stimmung):
    # 5. Ab hier verwenden wir wieder bekanntes Python.
    # get() sucht die Stimmung im Dictionary und hat einen Standardwert.
    idee = IDEEN.get(stimmung, "Dafür haben wir noch keine Idee.")

    return f"""
        <h1>Deine Idee</h1>
        <p>{idee}</p>
        <a href="/">Zurück zur Auswahl</a>
    """


# 6. Diese Zeile startet den lokalen Server, wenn wir die Datei ausführen.
if __name__ == "__main__":
    app.run(debug=True)
