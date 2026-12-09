- **I created a folder for my work and entered it.**

  ```bash
  mkdir ILP-31-32-server
  cd ILP-31-32-server
  ```

- **I created and activated a virtual environment.**

  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

- **I downloaded my teacher’s project from GitHub and entered its folder.**

  ```bash
  git clone git@github.com:CTF-26d/ILP-31-32-server-alexalves-dci.git
  cd ILP-31-32-server-alexalves-dci
  ```

- **I opened the project in VS Code.**

  ```bash
  code .
  ```

  In the new VS Code terminal, I activated the existing environment:

  ```bash
  source ../.venv/bin/activate
  ```

- **I installed the packages listed in `requirements.txt`.**

  ```bash
  python3 -m pip install -r requirements.txt
  ```

- **I started the teacher’s Flask example.**

  ```bash
  python3 live/01-ideenfinder.py
  ```

  I opened `http://127.0.0.1:5000` in my browser. I used **Ctrl + C** in the terminal to stop the server.

- **I explored how a route connects a web address to a Python function.**

  ```python
  @app.route("/")
  def home():
      return "<h1>Hello!</h1>"
  ```

  Opening `/` makes Flask run `home()` and send its response to the browser.

- **I chose my app’s name and purpose: Been & Dream.**

  My goal is to let visitors enter visited cities and dream destinations, then see them on one map with two pin colours.

- **I changed the homepage in `project/starter.py`.**

  ```html
  <h1>Been &amp; Dream</h1>
  ```

- **I added a form with two text areas and a button.**

  ```html
  <form action="/cities" method="get">
      <textarea name="visited"></textarea>
      <textarea name="dreams"></textarea>
      <button type="submit">Show my cities</button>
  </form>
  ```

  Visitors enter one city per line. Clicking the button sends their entries to `/cities`.

- **I made Python read the submitted text.**

  ```python
  visited_text = request.args.get("visited", "")
  dreams_text = request.args.get("dreams", "")
  ```

- **I wrote a function to turn that text into clean lists.**

  ```python
  def clean_city_list(text):
      cities = []

      for city in text.splitlines():
          city = city.strip()
          if city:
              cities.append(city)

      return cities
  ```

  This separates the lines, removes surrounding spaces, and skips empty lines.

- **I created the HTML template for the city lists.**

  From the repository folder, I used:

  ```bash
  mkdir -p project/templates
  touch project/templates/cities.html
  code project/templates/cities.html
  ```

  I used template loops to display the cities:

  ```html
  {% for city in visited %}
      <li>{{ city }}</li>
  {% endfor %}
  ```

- **I connected the Python lists to the HTML template.**

  ```python
  return render_template(
      "cities.html",
      visited=visited,
      dreams=dreams
  )
  ```

- **I added `/api/cities` to return the same submitted cities as JSON.**

  ```python
  return {
      "visited": clean_city_list(visited_text),
      "want_to_visit": clean_city_list(dreams_text)
  }
  ```

  Returning a dictionary lets Flask create a JSON response.

- **I added `requests` to `requirements.txt` and installed it.**

  ```bash
  python3 -m pip install -r requirements.txt
  ```

  This package lets Python request information from another server.

- **I created `project/city_search.py` to try searching for a city.**

  I ran it with:

  ```bash
  python3 project/city_search.py
  ```

  I typed a name when the terminal asked:

  ```text
  Enter a city: Lisbon
  ```

- **I used Nominatim to search OpenStreetMap data.**

  My request used these search settings:

  ```python
  params={
      "city": city_name,
      "format": "jsonv2",
      "limit": 3
  }
  ```

  The request also included an application identifier and a timeout.

- **I converted the search response into Python data.**

  ```python
  results = response.json()
  ```

  Each result contained information such as:

  ```text
  Place: Lisboa, Portugal
  Latitude: 38.7077507
  Longitude: -9.1365919
  ```

- **I displayed numbered matches and tested choosing one in the terminal.**

  ```python
  for number, place in enumerate(results, start=1):
      print(number, "-", place["display_name"])
  ```

  I also added a message when no match was found:

  ```text
  No matching city was found.
  ```

- **I put the search request inside a reusable function.**

  ```python
  def search_city(city_name):
      # The search request is inside this function.
      ...
  ```

  I called it with:

  ```python
  results = search_city(city_name)
  ```

- **I separated the terminal test from the reusable function.**

  ```python
  if __name__ == "__main__":
      city_name = input("Enter a city: ")
  ```

  I placed the terminal questions and display code inside this block so importing the function would not start them.

- **I imported the search function into `starter.py`.**

  ```python
  from city_search import search_city
  ```

- **I added a `/search` route and `search_results.html`.**

  I tested the search in my browser at:

  ```text
  http://127.0.0.1:5000/search?city=Lisbon
  ```

  I also made city names clickable. Clicking one opens its possible matches. This is an intermediate feature; my intended final flow should search automatically after form submission.

- **I added `folium` to `requirements.txt` and installed it.**

  ```bash
  python3 -m pip install -r requirements.txt
  ```

  Folium lets me create a map using Python.

- **I created a world map inside the `/cities` route.**

  ```python
  travel_map = folium.Map(
      location=[20, 0],
      zoom_start=2
  )
  ```

  These settings control the starting view, not city pins.

- **I passed the generated map to `cities.html`.**

  I added this argument to `render_template()`:

  ```python
  map_html=travel_map._repr_html_()
  ```

  In the template, I displayed it with:

  ```html
  <div>{{ map_html | safe }}</div>
  ```

- **I adjusted the map’s height so the city lists remained visible.**

  ```python
  travel_map.get_root().height = "450px"
  ```

- **I ran my app to check the results.**

  ```bash
  python3 project/starter.py
  ```

  I entered cities on the homepage and submitted the form. The results page displayed the map and both city lists.

**Where I am now:** my form, city lists, JSON response, city search, and map work. I have not connected the submitted cities to coloured map pins yet.

**My intended final flow:** enter both city lists → click **“Show my map”** → see visited cities and dream destinations as pins in two colours.

## My progress — 9 December

- **I continued from the previous version of my app.**

  My homepage already accepted two city lists. The results page displayed a map and the lists, but the map had no pins yet.

- **I updated `project/city_search.py` to remember search results.**

  I used a dictionary to store results:

  ```python
  saved_searches = {}
  ```

  Before searching online, my function checks whether it already has the result:

  ```python
  if search_key in saved_searches:
      return saved_searches[search_key]
  ```

  After a successful search, it remembers the result:

  ```python
  saved_searches[search_key] = results
  ```

  These results stay in memory while the Python process is running. They are not permanently saved.

- **I made the search key ignore capitalisation and surrounding spaces.**

  ```python
  search_key = city_name.strip().casefold()
  ```

  This lets entries such as `Lisbon` and `lisbon` reuse the same saved result.

- **I added a pause between online searches.**

  ```python
  sleep(1.1)
  ```

  I also used a lock so searches happen one at a time:

  ```python
  search_lock = Lock()
  ```

  The search code runs inside:

  ```python
  with search_lock:
  ```

  This helps my app respect the search service’s request limit.

- **I changed the search parameter from `"city"` to `"q"`.**

  ```python
  params={
      "q": city_name,
      "format": "jsonv2",
      "limit": 3
  }
  ```

  This allows visitors to include a country or region, such as `Lisbon, Portugal`.

- **I added imports to `starter.py` for handling search errors and displaying place names safely.**

  ```python
  import requests
  from html import escape
  ```

  I kept my existing Flask, city-search, and Folium imports.

- **I connected both submitted city lists to the map inside the `/cities` route.**

  I organised them into two groups:

  ```python
  groups = [
      (visited, "blue", "Visited"),
      (dreams, "green", "Want to visit")
  ]
  ```

  Each group contains its city list, pin colour, and status.

- **I used loops to search every submitted city automatically.**

  ```python
  for cities, colour, status in groups:
      for city in cities:
          matches = search_city(city)
  ```

  Visitors no longer need to click each city to create its pin.

- **I used the first search match for each city.**

  ```python
  place = matches[0]
  ```

  This means my app uses the search service’s first result. It does not always guarantee the place the visitor intended.

- **I converted the coordinates into numbers.**

  ```python
  position = [
      float(place["lat"]),
      float(place["lon"])
  ]
  ```

  Latitude and longitude tell the map where to put the pin.

- **I added a coloured marker for each city found.**

  ```python
  folium.Marker(
      location=position,
      popup=escape(place["display_name"] + " — " + status),
      icon=folium.Icon(color=colour)
  ).add_to(travel_map)
  ```

  Visited cities have blue pins. Dream destinations have green pins. Clicking a pin shows the matched place name and status.

- **I adjusted the map to show all the pins.**

  I collected their positions:

  ```python
  positions.append(position)
  ```

  Then I adjusted the map’s view:

  ```python
  if positions:
      travel_map.fit_bounds(positions, max_zoom=10)
  ```

- **I added messages for unsuccessful searches.**

  If a city has no matches, I record a message and continue with the other cities:

  ```python
  if not matches:
      problems.append("City not found: " + city)
      continue
  ```

  I also catch failed internet requests:

  ```python
  except requests.RequestException:
      problems.append("Search unavailable for: " + city)
  ```

- **I updated `project/templates/cities.html` to explain the colours and display problems.**

  I placed this directly below the map:

  ```html
  <p>Blue pins: visited. Green pins: want to visit.</p>

  {% for problem in problems %}
      <p>{{ problem }}</p>
  {% endfor %}
  ```

  I also removed an extra closing `</li>` tag.

- **I fixed a file-location error.**

  When I started Flask, Python reported:

  ```text
  ModuleNotFoundError: No module named 'city_search'
  ```

  I checked the project folder:

  ```bash
  ls -la project
  ```

  Then I searched for the missing file:

  ```bash
  find . -iname '*city*search*'
  ```

  I found `city_search.py` in the main repository folder and moved it beside `starter.py`:

  ```bash
  mv city_search.py project/
  ```

- **I started the Flask server again.**

  ```bash
  python3 project/starter.py
  ```

- **I added a helpful message to the homepage.**

  ```html
  <p>For more accurate results, include the country—for example: Lisbon, Portugal.</p>
  ```

  The country is optional, but it helps distinguish places with the same name.

- **I tested the app and confirmed that the pins appeared.**

  My app now follows my intended flow:

  **Enter visited cities and dream destinations → submit the form → see both groups on one map with different coloured pins.**

### My current result

My automatic map flow is working. Visitors do not need to open the separate search pages to create pins.

My app uses the first search match, so ambiguous names can still produce an unintended location. Including the country helps make the result more accurate.

## Further progress — 9 December

- **I tested my app and confirmed that the coloured pins worked.**

  Visitors can enter both city lists and submit the form. The map displays:
  
  - Blue pins for visited cities.
  - Green pins for dream destinations.

- **I tried adding a “Save my map as PDF” button.**

  ```html
  <button type="button" onclick="window.print()">
      Save my map as PDF
  </button>
  ```

  `window.print()` opens the browser’s print window. It does not create a PDF automatically.

  The print preview had layout and marker problems, so I replaced this option.

- **I tried downloading the interactive map as an HTML file.**

  I imported `Response` from Flask:

  ```python
  from flask import Flask, render_template, request, Response
  ```

  I used a response header to tell the browser to download the generated map:

  ```python
  headers={
      "Content-Disposition":
          'attachment; filename="Been-and-Dream.html"'
  }
  ```

  The file downloaded, but opening it directly caused OpenStreetMap to block its background tiles.

- **I tested the downloaded file through a temporary local server.**

  In a WSL terminal, I ran:

  ```bash
  python3 -m http.server 8000 --bind 127.0.0.1 --directory /mnt/c/Users/Alex_ThinkPad/Downloads
  ```

  I opened:

  ```text
  http://127.0.0.1:8000/Been-and-Dream.html
  ```

  The saved map displayed correctly through that server. However, I did not want visitors to need terminal commands.

- **I replaced the download option with “Open map in a new tab.”**

  Inside the `/cities` route in `starter.py`, I added:

  ```python
  if request.args.get("view") == "map":
      travel_map.get_root().height = "100%"

      return Response(
          travel_map.get_root().render(),
          mimetype="text/html"
      )
  ```

  When the URL contains `view=map`, Flask returns only the map instead of the full results page.

  I removed the old download header.

- **I added the new-tab link to `cities.html`.**

  ```html
  <p>
      <a href="{{ url_for('show_cities',
                          visited=request.args.get('visited', ''),
                          dreams=request.args.get('dreams', ''),
                          view='map') }}"
         target="_blank"
         rel="noopener">
          Open map in a new tab
      </a>
  </p>
  ```

  The link carries the visitor’s city entries to the map route.

  `target="_blank"` opens another browser tab or window. The original results page remains open.

- **I corrected an indentation error.**

  The code inside an `if` statement must be indented further:

  ```python
  if request.args.get("view") == "map":
      travel_map.get_root().height = "100%"
  ```

  Inside my route function, the `if` has four spaces before it, and its body has eight.

- **I tested opening the map in another tab.**

  It worked. The new tab displays the interactive map and its pins.

  Flask must remain running while I use the app.

- **I created a CSS file to style my pages.**

  My stylesheet belongs here:

  ```text
  project/
  ├── starter.py
  ├── static/
  │   └── style.css
  └── templates/
      └── cities.html
  ```

  Flask uses `static` for files such as CSS and `templates` for HTML templates.

- **I connected the stylesheet to `cities.html`.**

  Inside `<head>`, I added:

  ```html
  <link rel="stylesheet"
        href="{{ url_for('static', filename='style.css') }}">
  ```

  This tells the browser where to load the CSS.

- **I connected the same stylesheet to my homepage.**

  My homepage HTML is written directly inside `home()`, so I used:

  ```html
  <link rel="stylesheet" href="/static/style.css">
  ```

  I placed this inside the returned HTML, before the heading.

- **I styled the background, text, spacing, links, map frame, and buttons.**

  For example, I styled the page with:

  ```css
  body {
      font-family: Arial, sans-serif;
      background-color: #f0f5f8;
      color: #243746;
      max-width: 1100px;
      margin: 0 auto;
      padding: 24px;
  }
  ```

  I styled the main heading with:

  ```css
  h1 {
      color: #176b87;
      text-align: center;
      font-size: 36px;
  }
  ```

  I styled buttons with:

  ```css
  button {
      background-color: #176b87;
      color: white;
      padding: 12px 20px;
      border: none;
      border-radius: 8px;
      cursor: pointer;
  }
  ```

  CSS changes the appearance of the page without changing my Python logic.

- **I investigated why the CSS was not loading.**

  I opened:

  ```text
  http://127.0.0.1:5000/static/style.css
  ```

  Flask initially showed “Not Found.”

  I checked for saved CSS files:

  ```bash
  find . -iname '*.css'
  ```

  At first, the command found nothing. The stylesheet was open in VS Code but had not been saved to disk.

- **I saved the stylesheet in the correct location.**

  I clicked its editor tab and pressed **Ctrl + S**.

  Running the search again showed:

  ```text
  ./project/static/style.css
  ```

  After restarting Flask and refreshing the homepage, the styling appeared.

- **I kept the JSON link for the assignment.**

  ```html
  <p>
      <a href="/api/cities">View city data as JSON</a>
  </p>
  ```

  The homepage link has no submitted city entries, so it returns empty lists. The JSON link on the results page includes the submitted cities.

- **I added a direct link to the HTML map page.**

  ```html
  <p><a href="/cities">Open the map page</a></p>
  ```

  This meets the task’s instruction to link from the homepage to both the HTML route and the JSON route.

  Without submitted entries, this link opens an empty map. The form remains the normal way to enter cities.

### My current result

My app now lets visitors:

- Enter visited cities and dream destinations.
- See their cities on one map with two pin colours.
- Click pins to read the matched place names.
- Open the map by itself in another tab.
- View the submitted city names as JSON.
- Use pages styled with CSS.

I removed the PDF and HTML-download options. My current map feature stays served through Flask.

The app uses the first city-search match, so including the country helps avoid matching the wrong place.