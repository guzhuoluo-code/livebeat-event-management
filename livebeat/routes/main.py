from flask import Blueprint, render_template, request
from livebeat.models import Event
from sqlalchemy import or_

main = Blueprint('main', __name__)

@main.route("/")
@main.route("/home")
def home():
    Event.update_inactive_events()
    genre = request.args.get('genre')
    search_query = request.args.get('search')
    
    if search_query:
        events = Event.query.filter(
            or_(
                Event.title.ilike(f'%{search_query}%'),
                Event.artist.ilike(f'%{search_query}%'),
                Event.venue.ilike(f'%{search_query}%')
            )
        ).all()
        selected_genre = None
        search_term = search_query
    elif genre:
        events = Event.query.filter_by(genre=genre).all()
        selected_genre = genre
        search_term = None
    else:
        events = Event.query.all()
        selected_genre = None
        search_term = None
    
    pop_count = Event.query.filter_by(genre='Pop').count()
    rock_count = Event.query.filter_by(genre='Rock').count()
    jazz_count = Event.query.filter_by(genre='Jazz').count()
    classical_count = Event.query.filter_by(genre='Classical').count()
    electronic_count = Event.query.filter_by(genre='Electronic').count()
    hiphop_count = Event.query.filter_by(genre='Hip-Hop').count()
    
    return render_template('home.html', events=events, selected_genre=selected_genre,
                           search_term=search_term,
                           pop_count=pop_count, rock_count=rock_count,
                           jazz_count=jazz_count, classical_count=classical_count,
                           electronic_count=electronic_count, hiphop_count=hiphop_count)

@main.route("/about")
def about():
    return render_template('about.html', title='About')