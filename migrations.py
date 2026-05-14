"""Одноразовая инициализация БД (аналог create_db_and_admin). Для схемы через Alembic используйте: flask db init / migrate / upgrade."""
import os

from dotenv import load_dotenv

load_dotenv()

from app import app  # noqa: E402
from models import db, User  # noqa: E402
from werkzeug.security import generate_password_hash  # noqa: E402

with app.app_context():
    db.create_all()
    superadmin = User.query.filter_by(username='superadmin').first()
    if not superadmin:
        initial_password = os.environ.get('SUPERADMIN_INITIAL_PASSWORD', 'superadmin')
        hashed_password = generate_password_hash(initial_password)
        superadmin = User(
            username='superadmin',
            password_hash=hashed_password,
            role='superadmin',
        )
        db.session.add(superadmin)
        db.session.commit()
        print('Суперадмин создан (логин: superadmin).')
