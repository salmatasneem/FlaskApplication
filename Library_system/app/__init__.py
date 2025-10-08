# app/__init__.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

# Initialise extensions
db = SQLAlchemy()
csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # Register extensions
    db.init_app(app)
    csrf.init_app(app)

    # Import and register blueprints
    from .routes import main_bp
    app.register_blueprint(main_bp)

    # Create tables on first request
    # @app.before_first_request
    with app.app_context():
    # def create_tables():
        db.create_all()
        seed_data()

    return app

def seed_data():
    """Insert some dummy books/journals if DB empty."""
    from .models import Book, Journal
    if not Book.query.first():
        books = [
            Book(title="Introduction to Algorithms", author="Cormen", category="Book"),
            Book(title="Flask Web Development", author="Miguel Grinberg", category="Book"),
        ]
        db.session.add_all(books)

    if not Journal.query.first():
        journals = [
            Journal(title="Nature", issue="2024-01", category="Journal"),
            Journal(title="Science", issue="2024-02", category="Journal"),
        ]
        db.session.add_all(journals)

    db.session.commit()
