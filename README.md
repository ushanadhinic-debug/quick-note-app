# Quick Note Application

A one-page note app. Python (Flask) backend, SQLite database, and a single HTML page that uses `fetch()` to save and load notes without reloading.

## Features
- `POST /notes` saves a note (JSON: `{"text": "..."}`)
- `GET /notes` returns all notes as JSON, newest first
- Notes stored in SQLite (`notes` table: `id`, `text`, `created_at`)
- Empty / whitespace-only notes are refused **on the server** (HTTP 400)
- Notes persist after the server restarts

## Setup
```bash
git clone <your-repo-url>
cd quick-note-app
python -m venv venv
# Windows: venv\Scripts\activate
source venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python app.py
```
Open http://127.0.0.1:5000 in your browser. `notes.db` is created automatically on first run.

## Test the API
```bash
curl -X POST http://127.0.0.1:5000/notes -H "Content-Type: application/json" -d '{"text":"hello"}'
curl http://127.0.0.1:5000/notes
curl -X POST http://127.0.0.1:5000/notes -H "Content-Type: application/json" -d '{"text":"   "}'   # -> 400
```

## Screenshot
![Screenshot](Screenshot_20261207_224157.jpg)

![Screenshot 2](Screenshot_20261207_224303.jpg)

## Project structure
```
app.py
requirements.txt
templates/
  base.html
  home.html
```
