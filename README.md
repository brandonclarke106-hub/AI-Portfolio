# AI Portfolio

A Django site showcasing my AI course projects.

## Run locally (Windows)

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py load_content
    python manage.py runserver

## Edit the content

All text lives in `portfolio/content.py`. After editing, run `python manage.py load_content`.
Images go in `portfolio/static/portfolio/img/`.

## Deploy

On Render, create a Blueprint from this repository; `render.yaml` sets everything up.
Set `DATABASE_URL` to a Postgres database to keep contact messages between deploys.
