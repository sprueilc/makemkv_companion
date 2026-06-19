import click
from dotenv import dotenv_values
import os
import questionary

def makemkv_select(makemkv_out_path: str):

    options = []
    # for root, dirs, files in os.walk(makemkv_out_path, topdown=True):
    #     for dir in dirs:
    #         options.append(dir)

    for entry in os.listdir(makemkv_out_path):
        if os.path.isdir(os.path.join(makemkv_out_path, entry)):
            options.append(entry)

    return questionary.select("Select a directory:", choices=options).ask()

def makemkv_directory():
    
    try:
        out_path = str(dotenv_values()['MAKEMKV_OUT_PATH'])
    except KeyError:
        out_path = str(questionary.path("Path to MakeMKV output directory.").ask())
        
        click.echo(f"Using {out_path} as the MakeMKV output directory.")
        click.echo("This path will be saved in a .env file for future use.")
        with open(".env", "a") as env_file:
            env_file.write(f"MAKEMKV_OUT_PATH={out_path}\n")

    selected_dir = makemkv_select(out_path)
    click.echo(f"Selected directory: {selected_dir}")

    return os.path.join(out_path, selected_dir)
