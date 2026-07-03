from flask import Blueprint, render_template, url_for, flash, redirect, request
from flask_login import login_required, current_user
from livebeat import db
from livebeat.models import Booking, Event
from livebeat.forms import BookingForm
from sqlalchemy import update

bookings = Blueprint('bookings', __name__)

@bookings.route("/event/<int:event_id>/book", methods=['GET', 'POST'])
@login_required
def book_event(event_id):
    Event.update_inactive_events()
    event = Event.query.get_or_404(event_id)
    if event.remaining_tickets <= 0 and event.status == 'Open':
        event.status = 'Sold Out'
        db.session.commit()

    if event.status != 'Open':
        flash('This event is not available for booking', 'danger')
        return redirect(url_for('events.event_detail', event_id=event.id))

    form = BookingForm()
    form.quantity.validators[1].max = min(10, event.remaining_tickets)
    if form.validate_on_submit():
        if form.quantity.data > event.remaining_tickets:
            flash(f'Only {event.remaining_tickets} tickets available', 'danger')
            return redirect(url_for('events.event_detail', event_id=event.id))
        
        stmt = update(Event).where(
            Event.id == event_id,
            Event.status == 'Open',
            Event.remaining_tickets >= form.quantity.data
        ).values(remaining_tickets=Event.remaining_tickets - form.quantity.data)
        result = db.session.execute(stmt)
        
        if result.rowcount == 0:
            db.session.refresh(event)
            flash(f'Only {event.remaining_tickets} tickets available', 'danger')
            return redirect(url_for('events.event_detail', event_id=event.id))
        
        event = Event.query.get(event_id)
        if event.remaining_tickets == 0:
            event.status = 'Sold Out'
        
        booking = Booking(
            quantity=form.quantity.data,
            price_at_booking=event.price,
            user_id=current_user.id,
            event_id=event.id
        )
        db.session.add(booking)
        db.session.commit()
        flash(f'Booking confirmed! Order ID: LB-2026-{booking.id}', 'success')
        return redirect(url_for('bookings.booking_history'))
    return render_template('book_event.html', title='Book Event', form=form, event=event)

@bookings.route("/bookings")
@login_required
def booking_history():
    bookings = Booking.query.filter_by(user_id=current_user.id).order_by(Booking.created_at.desc()).all()
    return render_template('booking_history.html', title='Booking History', bookings=bookings)

@bookings.route("/booking/<int:booking_id>/cancel", methods=['POST'])
@login_required
def cancel_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    if booking.user_id != current_user.id:
        flash('You can only cancel your own bookings', 'danger')
        return redirect(url_for('bookings.booking_history'))
    
    success, message = booking.cancel()
    
    if success:
        flash(message, 'success')
    else:
        flash(message, 'danger')
    
    return redirect(url_for('bookings.booking_history'))

@bookings.route("/booking/<int:booking_id>/update", methods=['GET', 'POST'])
@login_required
def update_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    if booking.user_id != current_user.id:
        flash('You can only edit your own bookings', 'danger')
        return redirect(url_for('bookings.booking_history'))
    
    if booking.status != 'Confirmed':
        flash('Only confirmed bookings can be updated', 'danger')
        return redirect(url_for('bookings.booking_history'))
    
    event = booking.event
    max_tickets = min(10, event.remaining_tickets + booking.quantity)
    
    form = BookingForm(obj=booking)
    form.quantity.validators[1].max = max_tickets
    
    if form.validate_on_submit():
        new_quantity = form.quantity.data
        
        if new_quantity == booking.quantity:
            flash('No changes made', 'info')
            return redirect(url_for('bookings.booking_history'))
        
        if new_quantity > booking.quantity:
            additional = new_quantity - booking.quantity
            if additional > event.remaining_tickets:
                flash(f'Only {event.remaining_tickets} additional tickets available', 'danger')
                return redirect(url_for('bookings.update_booking', booking_id=booking.id))
            
            stmt = update(Event).where(
                Event.id == event.id,
                Event.status == 'Open',
                Event.remaining_tickets >= additional
            ).values(remaining_tickets=Event.remaining_tickets - additional)
            result = db.session.execute(stmt)
            
            if result.rowcount == 0:
                db.session.refresh(event)
                flash(f'Only {event.remaining_tickets} additional tickets available', 'danger')
                return redirect(url_for('bookings.update_booking', booking_id=booking.id))
        else:
            released = booking.quantity - new_quantity
            event.remaining_tickets += released
            if event.status == 'Sold Out':
                event.status = 'Open'
        
        booking.quantity = new_quantity
        db.session.commit()
        flash(f'Booking updated! New quantity: {booking.quantity}', 'success')
        return redirect(url_for('bookings.booking_history'))
    
    return render_template('update_booking.html', title='Update Booking', form=form, booking=booking, event=event, max_tickets=max_tickets)

@bookings.route("/booking/<int:booking_id>/delete", methods=['POST'])
@login_required
def delete_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    if booking.user_id != current_user.id:
        flash('You can only delete your own bookings', 'danger')
        return redirect(url_for('bookings.booking_history'))
    
    event = booking.event
    
    if booking.status == 'Confirmed':
        event.remaining_tickets += booking.quantity
        if event.status == 'Sold Out':
            event.status = 'Open'
    
    db.session.delete(booking)
    db.session.commit()
    flash('Booking has been deleted!', 'success')
    return redirect(url_for('bookings.booking_history'))
