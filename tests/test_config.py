"""Unit tests of the config module."""

import os
import runpy
import shutil

import pytest

import src.config as conf


def test_create_folders():
    test_folder = "test_folder"
    if not os.path.exists(test_folder):
        pass
    else:
        shutil.rmtree(test_folder)

    conf.create_folders(test_folder)
    test_result = os.path.exists(test_folder)
    shutil.rmtree(test_folder)
    assert test_result


def test_config_constants():
    assert conf.PROJECT_NAME == "write_a_data_science_blog_post_project"


# Printed by `python -m src.config`, in definition order.
CONSTANTS = [
    "PROJECT_NAME",
    "DATA_FOLDER",
    "IMAGES_FOLDER",
]


def test_python_dash_m_prints_constants(capsys: pytest.CaptureFixture[str]) -> None:
    """python -m src.config prints each constant's name and value."""
    # The __main__ block also calls create_folders(), which prints one line per folder.
    folder_lines = []
    for folder in (conf.DATA_FOLDER, conf.IMAGES_FOLDER):
        if os.path.exists(folder):
            folder_lines.append(f"Folder '{folder}' already exists.")
        else:
            folder_lines.append(f"Folder '{folder}' created.")
    runpy.run_module("src.config", run_name="__main__")
    lines = capsys.readouterr().out.splitlines()
    expected = (
        ["Config"] + [f"{name} = {getattr(conf, name)!r}" for name in CONSTANTS] + folder_lines
    )
    assert lines == expected
