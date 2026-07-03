from datetime import datetime
from livebeat import db
from flask_login import UserMixin

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=True)
    first_name = db.Column(db.String(50), nullable=False)
    surname = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(60), nullable=False)
    contact_number = db.Column(db.String(20), nullable=True)
    street_address = db.Column(db.String(200), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    bookings = db.relationship('Booking', backref='user', lazy=True)
    comments = db.relationship('Comment', backref='user', lazy=True)
    events = db.relationship('Event', backref='user', lazy=True)

    @property
    def display_name(self):
        return f"{self.first_name} {self.surname}"

    def __repr__(self):
        return f"User('{self.display_name}', '{self.email}')"

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    artist = db.Column(db.String(100), nullable=False)
    genre = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(20), nullable=False, default='Open')
    price = db.Column(db.Float, nullable=False)
    venue = db.Column(db.String(200), nullable=False)
    date = db.Column(db.Date, nullable=False)
    time = db.Column(db.Time, nullable=False)
    total_tickets = db.Column(db.Integer, nullable=False)
    remaining_tickets = db.Column(db.Integer, nullable=False)
    description = db.Column(db.Text, nullable=True)
    image_url = db.Column(db.String(255), nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    bookings = db.relationship('Booking', backref='event', lazy=True)
    comments = db.relationship('Comment', backref='event', lazy=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"Event('{self.title}', '{self.artist}')"
    
    @staticmethod
    def update_inactive_events():
        from datetime import date
        from sqlalchemy import update
        today = date.today()
        stmt = update(Event).where(
            Event.date < today,
            Event.status.notin_(['Cancelled', 'Sold Out'])
        ).values(status='Inactive')
        db.session.execute(stmt)
        db.session.commit()

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quantity = db.Column(db.Integer, nullable=False)
    price_at_booking = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), nullable=False, default='Confirmed')
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"Booking('{self.id}', '{self.event.title}')"
    
    def cancel(self):
        if self.status != 'Confirmed':
            return False, 'Booking is not confirmed'
        
        try:
            event = Event.query.get(self.event_id)
            if not event:
                return False, 'Event not found'
            
            self.status = 'Cancelled'
            
            if event.status == 'Sold Out':
                event.status = 'Open'
            elif event.status == 'Inactive':
                pass
            elif event.status == 'Cancelled':
                pass
            
            event.remaining_tickets += self.quantity
            db.session.commit()
            return True, 'Booking cancelled successfully'
        except Exception as e:
            db.session.rollback()
            return False, f'Error cancelling booking: {str(e)}'

class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"Comment('{self.id}', '{self.event.title}')"