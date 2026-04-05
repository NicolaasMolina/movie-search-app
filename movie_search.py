import requests

api_key = "YOUR_API_KEY"  # Replace with your actual OMDB API key

print("Movie Search App")
print("===================")
print("Type 'q' to quit.")

while True:
    movie = input("Enter a movie name (or 'q' to quit): ").strip()
    if movie.lower() == "q":
        break

    print(f"Searching for movie: {movie}...")

    url = f"http://www.omdbapi.com/?apikey={api_key}&t={movie}"
    response = requests.get(url)
    data = response.json()

    if data.get("Response") == "False":
        print("Movie not found.")
        continue
    
    print("\n🎬 RESULTS")
    print("Title:", data.get("Title", "N/A"))
    print("Year:", data.get("Year", "N/A"))
    print("Director:", data.get("Director", "N/A"))
    print("IMDB Rating:", data.get("imdbRating", "N/A"))
    print("Genre:", data.get("Genre", "N/A"))
    print("Actors:", data.get("Actors", "N/A"))
    print("Plot:", data.get("Plot", "N/A"))
    print("===================")