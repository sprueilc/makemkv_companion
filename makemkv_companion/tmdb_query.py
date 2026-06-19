import click
from dotenv import dotenv_values
import os
import questionary
import tmdbsimple as tmdb

def tmdb_api_key():
    
    try:
        api_key = dotenv_values()['TMDB_API_KEY']
    except KeyError:
        api_key = questionary.password("Enter your TMDb API key.").ask()

        click.echo("This key will be saved in a .env file for future use.")
        with open(".env", "a") as env_file:
            env_file.write(f"TMDB_API_KEY={api_key}\n")

    return None

def tmdb_get_movie_details(movie_id):

    movie = tmdb.Movies(movie_id)
    response = movie.info()
    if response:
        return response
    else:
        click.echo("Failed to retrieve movie details.")
        return None

def tmdb_query(makekmv_selected_dir):

    #tmdb_api_key()
    query_type = questionary.select("Search for the movie using the directory name or enter a custom query:",
                                    choices=[f"Directory Name: {os.path.basename(makekmv_selected_dir)}", "Custom Query"]).ask()
    if query_type == f"Directory Name: {os.path.basename(makekmv_selected_dir)}":
        query_input = os.path.basename(makekmv_selected_dir)
    else:
        query_input = questionary.text("Enter the movie title to search on TMDb:").ask()

    api_key = dotenv_values()['TMDB_API_KEY']
    tmdb.API_KEY = api_key

    search = tmdb.Search()
    response = search.movie(query=query_input)

    if response["results"]:

        movie_selection = questionary.select("Select a movie:",
                                             choices=[f"{s['title']} ({s['release_date'][:4]}) - ID: {s['id']}" for s in response["results"]]).ask()
        return tmdb_get_movie_details(movie_selection.split(" - ID: ")[1])     
    else:
        click.echo("No results found for the given query.")
        return None
    


