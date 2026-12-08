# Mini Web App Lab

## Goal

Develop a small web application about your own topic. You decide which pages
it has and what Python should do for its visitors.

There is no finished project to complete. The small starter only creates the
connection between the browser and Python.

## Start

From the `python-server-lab` directory:

```bash
source .venv/bin/activate
python3 project/starter.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. Save the
file and reload the page after a change. Stop the server with `Ctrl + C`.

## 1. Choose an idea

Write three short comments before continuing:

```python
# My web application should ...
# Visitors can ...
# Python decides or processes ...
```

Your app could be an idea or activity finder, a small exhibition, a glossary,
a branching story, a generator, a random recommendation, or your own idea.

## 2. Build the foundation

Add the two new routes above the `if __name__ == "__main__":` block.

### Add links to the start page

- Adapt the start page to your topic.
- Use `<a href="...">...</a>` to link from the start page to the HTML route and the JSON route.

### Display an HTML file

- Create the `project/templates/` folder next to `starter.py`.
- Create a complete HTML file there with `<!doctype html>`, `<html>`, `<head>`, and `<body>`.
- Define some Python data about your topic, such as a dictionary with information about an exhibit.
- Import `render_template` from `flask` in `starter.py`.
- Create a route that uses `render_template()` to load your HTML file and pass it at least one value from your Python data.
- Display the value in your HTML file with `{{ ... }}`.
- See [Display a local HTML file](../CHEATSHEET-EN.md#display-a-local-html-file) and [Pass Python data to HTML](../CHEATSHEET-EN.md#pass-python-data-to-html) for examples.

### Serve data as JSON

- Create another route, such as `/api/data`.
- Return a Python dictionary from the route.
- Use at least one value from the same Python data as the HTML page.
- Flask converts the returned dictionary into a JSON response.
- Open the JSON route in your browser and look for the value that also appears on the HTML page.
- See [Return JSON](../CHEATSHEET-EN.md#return-json) for a route example and how to read the response with `response.json()`.

## 3. Develop your application

Decide what turns the separate pages into your project. You could use a
dynamic route such as `/character/<name>`, connect several choices, add more
data, improve navigation, or add simple colours and styles. Choose only the
extensions that fit your idea.

## Done when

- the Flask server starts without an error
- the start page links to the HTML route and the JSON route
- the HTML route shows a complete page with a value from Python
- the JSON route returns valid JSON with `Content-Type: application/json`
- at least one value from the same Python data appears in both responses
- the topic and text show your own decisions
- another person can try your application

## Continue if you want

- create several links with a loop
- use a variable part in a route
- handle unknown values with your own message
- move the start page into an HTML file too
- learn about forms and process user input

<details>
<summary>Hint 1: link to both routes</summary>

```html
<a href="/info">Open the info page</a>
<a href="/api/data">View the JSON data</a>
```

</details>

<details>
<summary>Hint 2: a variable value in the URL</summary>

```python
@app.route("/topic/<name>")
def show_topic(name):
    text = TOPICS.get(name, "This topic does not exist yet.")
    return f"<h1>{text}</h1>"
```

</details>
