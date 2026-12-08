from flask import Flask


app = Flask(__name__)


@app.route("/")
def home():
    return """
        <h1>Meine erste Flask-App</h1>
        <p>Der Server läuft. Was soll hier entstehen?</p>
    """


# Baue deine eigenen Routen oberhalb dieses Blocks.
if __name__ == "__main__":
    app.run(debug=True)
