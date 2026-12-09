# My web application should show visited cities and dream destinations on a map.
# Visitors can enter two lists of cities and display their map.
# Python processes the lists, searches for coordinates, and creates coloured pins.

from flask import Flask, render_template, request
from city_search import search_city
import folium
import requests
from html import escape
from flask import Flask, render_template, request, Response


app = Flask(__name__)
visited_cities = ["Lisbon", "Berlin"]
dream_cities = ["Tokyo", "Cairo"]

def clean_city_list(text):
    cities = []

    for city in text.splitlines():
        city = city.strip()
        if city:
            cities.append(city)

    return cities


@app.route("/")
def home():
    return """
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <link rel="stylesheet" href="/static/style.css">

        <h1>Been &amp; Dream</h1>
        <p>Your past adventures and future destinations, on one map.</p>

        <form action="/cities" method="get">
            <p>
                <label for="visited">Cities you have visited:</label><br>
                <textarea id="visited" name="visited" rows="5"></textarea>
            </p>

            <p>
                <label for="dreams">Cities you want to visit:</label><br>
                <textarea id="dreams" name="dreams" rows="5"></textarea>
            </p>

            <p>For more accurate results, include the country, for example: Lisbon, Portugal.</p>
            <button type="submit">Show my cities</button>
        </form>

        <p><a href="/cities">Open the map page</a></p>

        <p><a href="/api/cities">View city data as JSON</a></p>
    """

@app.route("/cities")
def show_cities():
    visited_text = request.args.get("visited", "")
    dreams_text = request.args.get("dreams", "")

    visited = clean_city_list(visited_text)
    dreams = clean_city_list(dreams_text)

    travel_map = folium.Map(
        location=[20, 0],
        zoom_start=2
    )
    travel_map.get_root().height = "450px"

    positions = []
    problems = []

    groups = [
        (visited, "blue", "Visited"),
        (dreams, "green", "Want to visit")
    ]

    for cities, colour, status in groups:
        for city in cities:
            try:
                matches = search_city(city)

                if not matches:
                    problems.append("City not found: " + city)
                    continue

                place = matches[0]

                position = [
                    float(place["lat"]),
                    float(place["lon"])
                ]

                folium.Marker(
                    location=position,
                    popup=escape(place["display_name"] + " — " + status),
                    icon=folium.Icon(color=colour)
                ).add_to(travel_map)

                positions.append(position)

            except requests.RequestException:
                problems.append("Search unavailable for: " + city)

    if request.args.get("view") == "map":
        travel_map.get_root().height = "100%"

        return Response(
            travel_map.get_root().render(),
            mimetype="text/html"
        )

    return render_template(
        "cities.html",
        visited=visited,
        dreams=dreams,
        map_html=travel_map._repr_html_(),
        problems=problems
    )

@app.route("/api/cities")
def city_data():
    visited_text = request.args.get("visited", "")
    dreams_text = request.args.get("dreams", "")

    return {
        "visited": clean_city_list(visited_text),
        "want_to_visit": clean_city_list(dreams_text)
    }

@app.route("/search")
def search():
    city_name = request.args.get("city", "").strip()
    status = request.args.get("status", "")

    if not city_name:
        return {"message": "Please provide a city name."}

    matches = search_city(city_name)

    return render_template(
        "search_results.html",
        city_name=city_name,
        matches=matches,
        status=status
    )

# Baue deine eigenen Routen oberhalb dieses Blocks.
if __name__ == "__main__":
    app.run(debug=True)
