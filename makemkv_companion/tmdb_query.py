import click
from dotenv import dotenv_values
import os
import questionary
import requests
import tmdbsimple as tmdb

headers = {"accept": "application/json"}

def tmdb_api_key():
    
    try:
        api_key = dotenv_values()['TMDB_API_KEY']
    except KeyError:
        api_key = questionary.password("Enter your TMDb API key.").ask()

        click.echo("This key will be saved in a .env file for future use.")
        with open(".env", "a") as env_file:
            env_file.write(f"TMDB_API_KEY={api_key}\n")

    return 1

# def tmdb_authenticate(api_key,
#                       url,
#                       headers):
    
#     params = {"api_key": api_key}
#     response = requests.get(f"{url}/token/new", headers=headers, params=params)
#     if response.status_code == 200:
#         return response.json()["request_token"]
#     else:
#         click.echo("Failed to authenticate with TMDb. Please check your API key.")
#         return None

def tmdb_get_movie_details(movie_id):

    movie = tmdb.Movies(movie_id)
    response = movie.info()
    if response:
        return response
    else:
        click.echo("Failed to retrieve movie details.")
        return None

def tmdb_query(query,
                url = "https://api.themoviedb.org/3/search",
                headers = {"accept": "application/json"}):

    tmdb_api_key()

    api_key = dotenv_values()['TMDB_API_KEY']
    # tmdb_authenticate(api_key,
    #                   url,
    #                   headers)

    tmdb.API_KEY = api_key
    search = tmdb.Search()
    response = search.movie(query=query)
    print(response['results'])
    if response["results"]:
        movie_selection = questionary.select("Select a movie:", choices=[f"{s['title']} ({s['release_date'][:4]}) - ID: {s['id']}" for s in search.results]).ask()
        return tmdb_get_movie_details(movie_selection.split(" - ID: ")[1])     
    else:
        click.echo("No results found for the given query.")
        return None
    


