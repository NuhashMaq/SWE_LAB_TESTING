# Incremental Multi-Level Website Testing Using Python and Pytest

A small Flask project designed for incremental, modular testing across three levels:

- **Level 1:** basic static page
- **Level 2:** forms + backend validation
- **Level 3:** login + SQLite database CRUD

## Folder structure

- `app/__init__.py` - app factory, registers blueprints
- `app/level1/` - static page
- `app/level2/` - contact form + validation
- `app/level3/` - authentication + database models + protected CRUD
- `run.py` - entry point
- `tests/` - pytest unit + functional tests (one folder per level)

## Quick start

1) Create/activate a virtual environment

2) Install dependencies

- Install from `requirements.txt`

3) Run the app

- `python run.py`

Then open:
- `/` (Level 1)
- `/level2/contact` (Level 2)
- `/level3/login` then `/level3/dashboard` (Level 3)

## Run tests

From the project folder:
- `pytest`

## Notes

- CSRF is disabled to keep tests simple.
- `/level3/login` logs you in as a default `admin` user (created on demand).
- The notes CRUD API lives under `/level3/notes` (JSON endpoints).
