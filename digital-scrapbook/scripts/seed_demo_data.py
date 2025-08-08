import os
import random
from datetime import datetime, timedelta

from app import app, db, Wish

NAMES = [
    ("Alice", "Daughter"),
    ("Bob", "Son"),
    ("Carol", "Friend"),
    ("David", "Colleague"),
]
MESSAGES = [
    "Happy 60th! Thank you for your endless love.",
    "To many more adventures ahead!",
    "You inspire everyone around you.",
    "Cheers to your kindness and strength!",
]

with app.app_context():
    db.drop_all()
    db.create_all()
    now = datetime.utcnow()
    for i in range(8):
        name, rel = random.choice(NAMES)
        msg = random.choice(MESSAGES)
        w = Wish(name=name, relationship=rel, message=msg, created_at=now - timedelta(days=i))
        db.session.add(w)
    db.session.commit()
    print("Seeded demo wishes.")