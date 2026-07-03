from flask import Blueprint, render_template, url_for, flash, redirect, request
from flask_login import login_required, current_user
from livebeat import db
from livebeat.models import Event
from livebeat.forms import EventForm
from datetime import date, datetime

events = Blueprint('events', __name__)

@events.route("/event/new", methods=['GET', 'POST'])
@login_required
def new_event():
    form = EventForm()
    if form.validate_on_submit():
        event = Event(
            title=form.title.data,
            artist=form.artist.data,
            genre=form.genre.data,
            status='Open',
            price=form.price.data,
            venue=form.venue.data,
            date=form.date.data,
            time=form.time.data,
            total_tickets=form.total_tickets.data,
            remaining_tickets=form.total_tickets.data,
            description=form.description.data,
            image_url=form.image_url.data,
            user_id=current_user.id
        )
        db.session.add(event)
        db.session.commit()
        flash('Your event has been created!', 'success')
        return redirect(url_for('main.home'))
    return render_template('create_event.html', title='New Event', form=form, legend='New Event')

@events.route("/event/<int:event_id>")
def event_detail(event_id):
    Event.update_inactive_events()
    event = Event.query.get_or_404(event_id)
    return render_template('event_detail.html', title=event.title, event=event)

@events.route("/event/<int:event_id>/update", methods=['GET', 'POST'])
@login_required
def update_event(event_id):
    event = Event.query.get_or_404(event_id)
    if event.user_id != current_user.id:
        flash('You can only update your own events', 'danger')
        return redirect(url_for('events.event_detail', event_id=event.id))
    form = EventForm()
    if form.validate_on_submit():
        booked_tickets = event.total_tickets - event.remaining_tickets
        if form.total_tickets.data < booked_tickets:
            flash(f'Total tickets cannot be lower than the {booked_tickets} tickets already booked.', 'danger')
            return render_template('create_event.html', title='Update Event', form=form, legend='Update Event')

        event.title = form.title.data
        event.artist = form.artist.data
        event.genre = form.genre.data
        event.price = form.price.data
        event.venue = form.venue.data
        event.date = form.date.data
        event.time = form.time.data
        event.total_tickets = form.total_tickets.data
        event.remaining_tickets = form.total_tickets.data - booked_tickets
        event.description = form.description.data
        event.image_url = form.image_url.data
        if event.status != 'Cancelled':
            if event.remaining_tickets == 0:
                event.status = 'Sold Out'
            elif event.date < date.today():
                event.status = 'Inactive'
            else:
                event.status = 'Open'
        event.updated_at = datetime.utcnow()
        db.session.commit()
        flash('Your event has been updated!', 'success')
        return redirect(url_for('events.event_detail', event_id=event.id))
    elif request.method == 'GET':
        form.title.data = event.title
        form.artist.data = event.artist
        form.genre.data = event.genre
        form.price.data = event.price
        form.venue.data = event.venue
        form.date.data = event.date
        form.time.data = event.time
        form.total_tickets.data = event.total_tickets
        form.description.data = event.description
        form.image_url.data = event.image_url
    return render_template('create_event.html', title='Update Event', form=form, legend='Update Event')

@events.route("/event/<int:event_id>/cancel", methods=['POST'])
@login_required
def cancel_event(event_id):
    event = Event.query.get_or_404(event_id)
    if event.user_id != current_user.id:
        flash('You can only cancel your own events', 'danger')
        return redirect(url_for('events.event_detail', event_id=event.id))
    event.status = 'Cancelled'
    event.updated_at = datetime.utcnow()
    db.session.commit()
    flash('Your event has been cancelled!', 'success')
    return redirect(url_for('main.home'))
