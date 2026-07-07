# Vaultkey — Password Generator

A small Flask app that generates strong random passwords with a live entropy/strength dial.

## Run locally

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Visit `http://127.0.0.1:5000`.

## Project structure

```
password-generator/
├── app.py                 # Flask backend, handles GET/POST on "/"
├── templates/
│   └── index.html         # plain HTML form, no JavaScript
├── static/
│   └── style.css
├── requirements.txt
├── Procfile               # for Render/Heroku-style deploys
└── .gitignore
```

## Deploying

GitHub itself only hosts static files (GitHub Pages), so a Flask app needs a host that
can run Python, with the code pulled from your GitHub repo. Render's free tier is the
easiest option — see the step-by-step guide provided alongside this project.
