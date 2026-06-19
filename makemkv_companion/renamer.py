import click
import os
import questionary

def rename_files(input_path,
                 movie_info):
    
    sizes = []
    for filename in os.listdir(input_path):
        if filename.endswith((".mkv", ".mp4", ".avi")):
            file_size = os.path.getsize(os.path.join(input_path, filename))
            sizes.append((filename, file_size))
    
    selected_file = questionary.select("Select the primary movie file:", choices=[f"{s[0]} ;; {s[1] / (1024 * 1024):.2f} MB" for s in sizes]).ask()
    selected_filename = selected_file.split(" ;; ")[0]

    files = [f for f in os.listdir(input_path) if f != "extras"]
    os.makedirs(os.path.join(input_path, "extras"), exist_ok=True)

    type_of_media = questionary.select("Select the type of media:", choices=["BluRay", "UHD BluRay", "DVD"]).ask()
    type_of_media = str.replace(type_of_media, " ", ".")
    resoultion_dict = {
        "BluRay": "1080p",
        "UHD.BluRay": "2160p",
        "DVD": "480p"
    }

    for filename in files:
        if filename == selected_filename and filename.endswith((".mkv", ".mp4", ".avi")):
            old_path = os.path.join(input_path, filename)
            # This is to be based on a template that can be customized in the future.
            new_filename = f"{str.replace(movie_info['title'], ' ', '.')}.{movie_info['release_date'][:4]}.{resoultion_dict[type_of_media]}.{type_of_media}.REMUX.English.mkv"
            new_path = os.path.join(input_path, new_filename)
            click.echo(f"Renaming {old_path} to {new_path}")
            os.rename(old_path, new_path)
        else:
            filename = filename.strip()
            filename = filename.replace(" ", ".")
            old_path = os.path.join(input_path, filename)
            new_path = os.path.join(input_path, "extras", filename)
            click.echo(f"Moving {old_path} to {new_path}")
            os.rename(old_path, new_path)