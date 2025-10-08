# app/models.py
from . import db
from datetime import date

class LibraryCard(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    branch = db.Column(db.String(120), nullable=False)
    year_of_graduation = db.Column(db.Integer, nullable=False)
    valid_upto = db.Column(db.Date, nullable=False)
    card_number = db.Column(db.String(20), unique=True, nullable=False)

    def __repr__(self):
        return f"<Card {self.card_number} ({self.name})>"

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(50), default="Book")  # "Book" or "Journal"

    def __repr__(self):
        return f"<Book {self.title}>"

class Journal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    issue = db.Column(db.String(20), nullable=False)
    category = db.Column(db.String(50), default="Journal")

    def __repr__(self):
        return f"<Journal {self.title} Issue:{self.issue}>"
    
    