# Flask Cheat Sheet

## The basic pattern

```python
from flask import Flask


app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello from Python!</h1>"


if __name__ == "__main__":
    app.run(debug=True)
```

```text
Browser -> URL -> Flask route -> Python function -> response
```

Start the app:

```bash
python3 app.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000). `debug=True`
automatically reloads saved changes. Only use this development mode locally.

## Routes

```python
@app.route("/")
def home():
    return "Start page"


@app.route("/info")
def info():
    return "Information page"
```

- a route connects a URL to the function below it
- each function needs a unique name
- new routes must appear above `app.run(...)`

A route can return a short HTML string directly. Use an HTML file for longer
pages.

## Display a local HTML file

An HTML template is a blueprint for a web page. Flask uses Jinja to turn the
template into the final HTML.

Flask automatically looks for HTML templates inside a folder named
`templates`:

```text
my-project/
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
<html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>My Flask page</title>
    </head>
    <body>
        <h1>This page is stored in an HTML file.</h1>
    </body>
</html>
```

The folder must be named `templates` and be next to `app.py`.
[Flask documentation for `render_template()`](https://flask.palletsprojects.com/en/stable/quickstart/#rendering-templates)

## Pass Python data to HTML

`app.py`:

```python
@app.route("/ideas")
def ideas():
    ideas = ["Walking", "Drawing", "Cooking"]
    return render_template("ideas.html", title="My ideas", ideas=ideas)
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

- `{{ title }}` displays one value
- `{% for ... %}` and `{% endfor %}` create a loop in the template
- `title="My ideas"` passes the text to `{{ title }}` in the template

For more on the `{{ ... }}` syntax, see the
[Jinja documentation on variables](https://jinja.palletsprojects.com/en/stable/templates/#variables).

## Return JSON

- Return a Python dictionary from the route.
- Flask converts it to JSON and sets the `Content-Type` to `application/json`.

```python
@app.route("/api/status")
def status():
    return {"status": "ready", "version": 1}
```

- Open [the JSON route](http://127.0.0.1:5000/api/status) in your browser while the Flask server is running.
- In your browser's developer tools, find `Content-Type` under **Network** in the request's response headers.
- In a Python environment with `requests`, use `response.json()` to read the response as usual.

```python
import requests

response = requests.get("http://127.0.0.1:5000/api/status", timeout=10)
response.raise_for_status()
print(response.json())
```

## Variable routes

```python
@app.route("/hello/<name>")
def greeting(name):
    return f"<h1>Hello {name}!</h1>"
```

`/hello/Ada` passes the string `"Ada"` to the function.

## Create links

Directly in HTML:

```html
<a href="/info">Open the info page</a>
```

Inside an HTML template, Flask can build the URL from the function name:

```html
<a href="{{ url_for('info') }}">Open the info page</a>
```

## Common problems

- `ModuleNotFoundError`: activate the virtual environment and install Flask
- `TemplateNotFound`: check the name, location, and spelling of `templates`
- `404 Not Found`: compare the route and browser URL
- old page still visible: save the file and reload the browser
- stop the server: press `Ctrl + C` in the terminal
