from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField, FloatField, IntegerField, DateField, TimeField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Length, Email, EqualTo, NumberRange, ValidationError

from livebeat.models import User

class RegistrationForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired(), Length(max=50)])
    surname = StringField('Surname', validators=[DataRequired(), Length(max=50)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    contact_number = StringField('Contact Number')
    street_address = StringField('Street Address')
    submit = SubmitField('Sign Up')

    def validate_email(self, email):
        existing_user = User.query.filter_by(email=email.data.lower()).first()
        if existing_user:
            raise ValidationError('That email is already registered. Please log in instead.')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')

class EventForm(FlaskForm):
    title = StringField('Event Title', validators=[DataRequired(), Length(max=100)])
    artist = StringField('Artist/Band', validators=[DataRequired(), Length(max=100)])
    genre = SelectField('Music Genre', choices=[('Rock', 'Rock'), ('Pop', 'Pop'), ('Jazz', 'Jazz'), ('Classical', 'Classical'), ('Electronic', 'Electronic'), ('Hip-Hop', 'Hip-Hop')], validators=[DataRequired()])
    price = FloatField('Ticket Price ($)', validators=[DataRequired(), NumberRange(min=0)])
    venue = StringField('Venue', validators=[DataRequired(), Length(max=200)])
    date = DateField('Event Date', validators=[DataRequired()])
    time = TimeField('Event Time', validators=[DataRequired()])
    total_tickets = IntegerField('Total Tickets', validators=[DataRequired(), NumberRange(min=1)])
    description = TextAreaField('Description')
    image_url = StringField('Image URL')
    submit = SubmitField('Submit')

class BookingForm(FlaskForm):
    quantity = IntegerField('Number of Tickets', validators=[DataRequired(), NumberRange(min=1, max=10)])
    submit = SubmitField('Book Now')

class CommentForm(FlaskForm):
    content = TextAreaField('Comment', validators=[DataRequired()])
    rating = SelectField('Rating', choices=[(1, '1 - Poor'), (2, '2 - Fair'), (3, '3 - Good'), (4, '4 - Very Good'), (5, '5 - Excellent')], validators=[DataRequired()], coerce=int)
    submit = SubmitField('Submit Comment')
