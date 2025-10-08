# app/forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, DateField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange, ValidationError

class LibraryCardForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=120)])
    branch = StringField("Branch", validators=[DataRequired(), Length(max=120)])
    year_of_graduation = IntegerField("Year of Graduation",
                                      validators=[DataRequired(), NumberRange(min=1900, max=2100)])
    valid_upto = DateField("Valid Upto (YYYY-MM-DD)",
                           validators=[DataRequired()], format='%Y-%m-%d')
    card_number = StringField("Library Card Number",
                              validators=[DataRequired(), Length(max=20)])
    submit = SubmitField("Create Card")

    def validate_card_number(self, field):
        from .models import LibraryCard
        if LibraryCard.query.filter_by(card_number=field.data).first():
            raise ValidationError("Card number already exists.")