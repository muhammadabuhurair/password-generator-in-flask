# 🔐 Vaultkey — Password Generator

A lightweight Flask app that generates strong, cryptographically secure random passwords — complete with a live entropy/strength dial. No JavaScript, no client-side tricks: every password is generated server-side using Python's `secrets` module.

**🌐 Live Demo:** [https://muhammadabuhuraira.pythonanywhere.com/](https://muhammadabuhuraira.pythonanywhere.com/)

## Features

- Adjustable password length (4–128 characters)
- Toggle uppercase, lowercase, digits, and symbols
- Option to exclude visually ambiguous characters (`I`, `l`, `1`, `O`, `0`)
- Cryptographically secure generation via Python's `secrets` module
- Real-time entropy calculation (in bits) with a strength rating: *weak → fair → strong → very strong*
- Animated strength dial reflecting password entropy

## Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** Plain HTML/CSS — no JavaScript required
- **Deployment:** Gunicorn-ready (Procfile included), hosted demo on PythonAnywhere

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

## How it works

1. The form posts selected options (length, character types, ambiguous-character avoidance) to `/`.
2. The backend builds a character pool based on your selections.
3. A password is generated using `secrets.choice()` for cryptographic randomness.
4. Entropy is calculated as `length × log2(pool size)` and mapped to a strength label and dial position.

## Deploying

GitHub itself only hosts static files (GitHub Pages), so a Flask app needs a host that can run Python, with the code pulled from your GitHub repo. Render's free tier is a good option, and this project's live demo is currently hosted on [PythonAnywhere](https://www.pythonanywhere.com/).

## License

This project is open source — feel free to use, modify, and share.