import click
from dotenv import dotenv_values
import os
import questionary
from makemkv_companion import tmdb_search

def makemkv_select(makemkv_out_path: str):

    options = []
    for root, dirs, files in os.walk(makemkv_out_path):
        for dir in dirs:
            options.append(dir)

    return questionary.select("Select a directory:", choices=options).ask()

def makemkv_directory():
    
    try:
        out_path = dotenv_values()['MAKEMKV_OUT_PATH']
    except KeyError:
        out_path = questionary.path("Path to MakeMKV output directory.").ask()
        
        click.echo(f"Using {out_path} as the MakeMKV output directory.")
        click.echo("This path will be saved in a .env file for future use.")
        with open(".env", "a") as env_file:
            env_file.write(f"MAKEMKV_OUT_PATH={out_path}\n")

    return out_path
