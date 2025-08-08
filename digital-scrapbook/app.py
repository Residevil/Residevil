import os
import json
from datetime import datetime
from pathlib import Path
from typing import Set

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
PHOTO_DIR = BASE_DIR / "static" / "media" / "photos"
AUDIO_DIR = BASE_DIR / "static" / "media" / "audio"
DB_PATH = BASE_DIR / "data" / "messages.db"

ALLOWED_AUDIO_EXTENSIONS: Set[str] = {"mp3", "m4a", "wav", "ogg"}

app = Flask(__name__, static_folder="static", template_folder="templates")
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-me-in-.env")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER_AUDIO"] = str(AUDIO_DIR)

# Ensure required directories exist
for directory in [DATA_DIR, PHOTO_DIR, AUDIO_DIR]:
    directory.mkdir(parents=True, exist_ok=True)


db = SQLAlchemy(app)


class Wish(db.Model):
    __tablename__ = "wishes"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    relationship = db.Column(db.String(120), nullable=True)
    message = db.Column(db.Text, nullable=False)
    audio_filename = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "relationship": self.relationship,
            "message": self.message,
            "audio_filename": self.audio_filename,
            "created_at": self.created_at.isoformat(),
        }


def allowed_audio_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_AUDIO_EXTENSIONS


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/timeline")
def timeline():
    timeline_json = DATA_DIR / "timeline.json"
    events = []
    if timeline_json.exists():
        try:
            with open(timeline_json, "r", encoding="utf-8") as f:
                events = json.load(f)
        except Exception:
            events = []
    return render_template("timeline.html", events=events)


@app.route("/slideshow")
def slideshow():
    photos_json = DATA_DIR / "photos.json"
    photos = []
    if photos_json.exists():
        try:
            with open(photos_json, "r", encoding="utf-8") as f:
                photos = json.load(f)
        except Exception:
            photos = []
    return render_template("slideshow.html", photos=photos)


@app.route("/messages", methods=["GET"])
def messages():
    wishes = Wish.query.order_by(Wish.created_at.desc()).all()
    return render_template("messages.html", wishes=wishes)


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name", "").strip()
    relationship = request.form.get("relationship", "").strip() or None
    message = request.form.get("message", "").strip()
    audio_file = request.files.get("audio")

    if not name or not message:
        flash("Name and message are required.", "error")
        return redirect(url_for("messages"))

    audio_filename = None
    if audio_file and audio_file.filename:
        if allowed_audio_file(audio_file.filename):
            filename = secure_filename(audio_file.filename)
            timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S%f")
            name_part = secure_filename(name.replace(" ", "_"))[:40]
            filename_root, ext = os.path.splitext(filename)
            final_filename = f"{timestamp}_{name_part}{ext}"
            save_path = AUDIO_DIR / final_filename
            audio_file.save(save_path)
            audio_filename = final_filename
        else:
            flash("Unsupported audio format. Please upload mp3, m4a, wav, or ogg.", "error")
            return redirect(url_for("messages"))

    wish = Wish(name=name, relationship=relationship, message=message, audio_filename=audio_filename)
    db.session.add(wish)
    db.session.commit()

    flash("Thank you for your message!", "success")
    return redirect(url_for("messages"))


@app.route("/api/wishes")
def api_wishes():
    wishes = Wish.query.order_by(Wish.created_at.desc()).all()
    return {"wishes": [w.to_dict() for w in wishes]}


@app.route("/healthz")
def healthz():
    return {"status": "ok"}


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)