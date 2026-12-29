# Config
#
# python -m src.config

import os

PROJECT_NAME = "write_a_data_science_blog_post_project"
DATA_FOLDER = "data/"
IMAGES_FOLDER = "images/"


def create_folders(folders=None):
    """
    Create folders.

    Parameters:
        None

    Returns:
        None
    """
    if folders is None:
        folders = [DATA_FOLDER, IMAGES_FOLDER]
    if isinstance(folders, list):
        pass
    elif isinstance(folders, str):
        folders = [folders]
    else:
        raise ValueError("Error: Input must be a list or a string")

    for current_folder in folders:
        if not os.path.exists(current_folder):
            os.makedirs(current_folder)
            print(f"Folder '{current_folder}' created.")
        else:
            print(f"Folder '{current_folder}' already exists.")


if __name__ == "__main__":
    print("Config")
    print(f"{PROJECT_NAME = }")
    print(f"{DATA_FOLDER = }")
    print(f"{IMAGES_FOLDER = }")

    create_folders()
else:
    pass
