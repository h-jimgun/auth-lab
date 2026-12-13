from app import app
from models import db, User, Note
from faker import Faker
import random

fake = Faker()

with app.app_context():
    db.drop_all()
    db.create_all()

    for _ in range(3):
        user = User(username=fake.user_name())
        user.set_password("password123")
        db.session.add(user)
        db.session.commit()

        for _ in range(3):
            note = Note(
                title=fake.sentence(nb_words=4),
                content=fake.paragraph(),
                user_id=user.id
            )
            db.session.add(note)
        db.session.commit()
    print("Seeded!")