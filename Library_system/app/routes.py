# app/routes.py
from flask import Blueprint, render_template, redirect, url_for, flash, request
from .models import Book, Journal, LibraryCard
from .forms import LibraryCardForm
from . import db

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Home page – quick links."""
    return render_template('index.html')

@main_bp.route('/books')
def books():
    books = Book.query.filter_by(category="Book").all()
    return render_template('books.html', books=books)

@main_bp.route('/journals')
def journals():
    journals = Journal.query.filter_by(category="Journal").all()
    return render_template('journals.html', journals=journals)

@main_bp.route('/cards')
def cards():
    cards = LibraryCard.query.all()
    return render_template('cards.html', cards=cards)

@main_bp.route('/cards/add', methods=['GET', 'POST'])
def add_card():
    form = LibraryCardForm()
    if form.validate_on_submit():
        card = LibraryCard(
            name=form.name.data,
            branch=form.branch.data,
            year_of_graduation=form.year_of_graduation.data,
            valid_upto=form.valid_upto.data,
            card_number=form.card_number.data
        )
        db.session.add(card)
        db.session.commit()
        flash(f"Library card {card.card_number} created!", "success")
        return redirect(url_for('main.cards'))
    return render_template('add_card.html', form=form)

@main_bp.route('/cards/<int:card_id>')
def view_card(card_id):
    card = LibraryCard.query.get_or_404(card_id)
    return render_template('card.html', card=card)