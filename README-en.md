# Websites with Flask

## Today

- understand how Python responds to a browser request
- start a small local web server with Flask
- connect URLs to Python functions
- create different HTML responses with Python
- build your own small web application using this pattern

## Recap

- functions run code and give back a result with `return`
- dictionaries associate keys with values
- conditions choose between different results
- loops process several entries
- HTML describes the content of a web page

## What is Flask?

- Flask is a Python library for web applications.
- Flask starts a server on our computer.

### What is a route?

- A route tells Flask which Python function should respond to a request for a particular URL path.
- In `http://127.0.0.1:5000/about`, the path is `/about`.
- `@app.route("/about")` registers the function immediately below it for that path.

Find more examples in the [Flask quickstart on routing](https://flask.palletsprojects.com/en/stable/quickstart/#routing).

### From request to response

- When you open a URL, the browser sends an HTTP request to the server.
- Flask finds the matching route and calls its Python function.
- Flask turns the function's return value into an HTTP response, such as a response containing HTML or JSON.

```text
Browser → HTTP request for /about → Flask → about()
Browser ← HTTP response with HTML ← Flask ← return value from about()
```

This diagram shows how the browser and server exchange requests and responses. [Clients and servers on MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works#clients_and_servers)

For this lab, use the local development server on your own computer for learning and testing.

## Setup

Run these commands in the `python-server-lab` folder.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## A first route

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello from Python!</h1>"
```

- `app = Flask(__name__)` creates our web application.
- `@app.route("/")` connects the start URL to the function below it.
- Flask calls `home()` when a browser requests that URL.
- The browser displays the string from `return` as HTML.
- For today, you can treat `__name__` as part of the Flask setup.

## Multiple routes and variable paths

```python
@app.route("/about")
def about():
    return "<h1>About me</h1>"


@app.route("/hello/<name>")
def greeting(name):
    return f"<h1>Hello {name}!</h1>"
```

- Each route responds to a different URL.
- The `<name>` part can change.
- With `/hello/Ada`, the function receives the value `"Ada"`.
- Links such as `<a href="/about">About me</a>` connect the pages.

## Example

We build a small idea finder with a start page and a dynamic route.

```bash
python3 live/01-ideenfinder.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

Look at the code together.

- Which URL belongs to which function?
- When does Flask call `home()`?
- How does the mood from the URL reach the function?
- Where does Python decide what the page displays?

Press `Ctrl + C` in the terminal to stop the server.

## Project

Apply this pattern to your own idea. The starter provides a running server
and a start page. You develop the theme, additional routes, Python logic,
and presentation yourself.

The Flask quickstart shows examples for both response formats in the project. [Render HTML templates](https://flask.palletsprojects.com/en/stable/quickstart/#rendering-templates) · [Return JSON from a route](https://flask.palletsprojects.com/en/stable/quickstart/#apis-with-json)

- [German task](./project/task-de.md)
- [English task](./project/task-en.md)
- [Flask cheat sheet](./CHEATSHEET-EN.md)
