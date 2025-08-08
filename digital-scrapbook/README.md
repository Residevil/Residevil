# Digital Memory Scrapbook — Mom's 60th

A simple, beautiful Flask website to celebrate a life journey with an interactive timeline, photo slideshow, and a message wall with optional audio.

## Features
- Interactive timeline from `data/timeline.json`
- Slideshow pulling images from `static/media/photos` and metadata from `data/photos.json`
- Message wall backed by SQLite where friends/family can submit wishes and optionally attach short audio clips
- Mobile-friendly design; easy to load on a tablet during the party

## Quickstart (Local)

1. Python 3.11+
2. Create a virtual environment and install dependencies:

```bash
cd digital-scrapbook
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. Run the app:

```bash
python app.py
```

Open `http://localhost:5000`.

The first run creates `data/messages.db` automatically.

## Content Preparation

- Place scanned photos in `static/media/photos`
- Edit `data/photos.json` with entries like:

```json
[
  {"src": "wedding_day.jpg", "caption": "Wedding Day", "date": "1990-06-15"}
]
```

- Edit `data/timeline.json` with events like:

```json
[
  {"date": "1990-06-15", "title": "Wedding Day", "description": "A beautiful ceremony.", "photo": "wedding_day.jpg"}
]
```

- Audio wishes uploaded from the Message Wall are saved into `static/media/audio`.

## Docker

```bash
docker build -t digital-scrapbook .
docker run -it --rm -p 8000:8000 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/static/media:/app/static/media \
  digital-scrapbook
```

Open `http://localhost:8000`.

## Deploying/Sharing

- Host on any service supporting Docker or Python (Railway, Fly.io, Render). Persist the `data` and `static/media` volumes.
- Share the URL with family after collecting wishes.

## Notes
- Allowed audio formats: mp3, m4a, wav, ogg
- To reset the message wall, delete `data/messages.db`