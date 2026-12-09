import requests
from time import sleep
from threading import Lock


saved_searches = {}
search_lock = Lock()


def search_city(city_name):
    search_key = city_name.strip().casefold()

    with search_lock:
        if search_key in saved_searches:
            return saved_searches[search_key]

        sleep(1.1)

        response = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={
                "q": city_name,
                "format": "jsonv2",
                "limit": 3
            },
            headers={
                "User-Agent": "BeenAndDream/0.1 (classroom project by alexalves-dci)"
            },
            timeout=10
        )

        response.raise_for_status()
        results = response.json()

        saved_searches[search_key] = results
        return results

if __name__ == "__main__":
    city_name = input("Enter a city: ")
    print("Searching for:", city_name)

    results = search_city(city_name)

    if results:
        for number, place in enumerate(results, start=1):
            print(number, "-", place["display_name"])
            print("Latitude:", place["lat"])
            print("Longitude:", place["lon"])
            print()

        choice = input("Choose a place number: ")

        if choice.isdigit() and 1 <= int(choice) <= len(results):
            selected_place = results[int(choice) - 1]
            print("You chose:", selected_place["display_name"])
            print("Latitude:", selected_place["lat"])
            print("Longitude:", selected_place["lon"])
        else:
            print("Please enter one of the listed numbers.")
    else:
        print("No matching city was found.")

    print("Location data: © OpenStreetMap contributors")