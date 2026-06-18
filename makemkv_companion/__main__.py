import click
from dotenv import dotenv_values
import questionary
from makemkv_companion import makemkv_out
from makemkv_companion import renamer
from makemkv_companion import tmdb_query


def main():

    click.echo("Welcome to MakeMKV Companion!")
    click.echo("Please follow the prompts to get started.")

    # Get the MakeMKV output directory from the user
    makemkv_selected_dir = makemkv_out.makemkv_directory()
    
    tmdb_query.tmdb_api_key()

    # Ask whether to search for the directory name or to enter a custom query.

    
    movie_info = tmdb_query.tmdb_query(makemkv_selected_dir)
    print(makemkv_selected_dir)
    renamer.rename_files(makemkv_selected_dir, movie_info)

if __name__ == "__main__":
    
    main()
