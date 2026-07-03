from livebeat import create_app, db, bcrypt
from livebeat.models import User, Event, Booking, Comment
from datetime import datetime, date, time

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    user1 = User(first_name='John', surname='Doe', email='john@example.com', password_hash=bcrypt.generate_password_hash('password123').decode('utf-8'), contact_number='1234567890', street_address='123 Main Street')
    
    db.session.add(user1)
    db.session.commit()

    event1 = Event(title='Lorde: The Solar Power Tour', artist='Lorde', genre='Pop', status='Open', price=125.00, venue='Olympiapark, Munich', date=date(2026, 8, 31), time=time(19, 0), total_tickets=8000, remaining_tickets=2500, description='Experience Lorde\'s critically acclaimed Solar Power Tour live. A mesmerizing performance featuring hits like \'Solar Power\', \'Green Light\', and \'Royals\'.', image_url='static/img/event_1.png', user_id=user1.id)
    
    event2 = Event(title='Lewis Capaldi: The Broken by Desire Tour', artist='Lewis Capaldi', genre='Pop', status='Open', price=95.00, venue='Olympiapark, Munich', date=date(2026, 9, 2), time=time(18, 30), total_tickets=6000, remaining_tickets=1800, description='Join Lewis Capaldi for an unforgettable night of heartfelt ballads and powerful vocals. Sing along to \'Someone You Loved\' and \'Before You Go\'.', image_url='static/img/event_2.png', user_id=user1.id)
    
    event3 = Event(title='Madison Beer: The Locket Tour', artist='Madison Beer', genre='Pop', status='Inactive', price=75.00, venue='Palacio Vistalegre, Madrid', date=date(2026, 5, 24), time=time(20, 0), total_tickets=4000, remaining_tickets=0, description='Madison Beer brings her The Locket Tour to Europe. A stunning pop performance with chart-topping hits and amazing stage production.', image_url='static/img/event_3.png', user_id=user1.id)
    
    event4 = Event(title='Muse: The WOW! Signal Tour', artist='Muse', genre='Rock', status='Open', price=145.00, venue='RBC Amphitheatre, Toronto', date=date(2026, 7, 15), time=time(19, 30), total_tickets=12000, remaining_tickets=3200, description='Muse returns with their spectacular The WOW! Signal Tour. Experience explosive rock with incredible visual effects and hits like \'Uprising\' and \'Starlight\'.', image_url='static/img/event_4.png', user_id=user1.id)
    
    event5 = Event(title='Jack White: Supply Chain Issues Tour', artist='Jack White', genre='Rock', status='Open', price=110.00, venue='RBC Amphitheatre, Toronto', date=date(2026, 7, 14), time=time(20, 0), total_tickets=8000, remaining_tickets=1500, description='Jack White brings his blistering rock performance to Toronto. Experience the raw energy of The White Stripes legend live.', image_url='static/img/event_5.png', user_id=user1.id)
    
    event6 = Event(title='Evanescence: Synthesis Live', artist='Evanescence', genre='Rock', status='Cancelled', price=85.00, venue='RBC Amphitheatre, Toronto', date=date(2026, 6, 29), time=time(19, 0), total_tickets=5000, remaining_tickets=5000, description='Evanescence presents Synthesis Live - a unique orchestral performance of their greatest hits including \'Bring Me to Life\' and \'My Immortal\'.', image_url='static/img/event_6.png', user_id=user1.id)
    
    event7 = Event(title='Masego: The Show Off Tour', artist='Masego', genre='Jazz', status='Open', price=65.00, venue='The O2 Arena, London', date=date(2026, 10, 18), time=time(20, 0), total_tickets=15000, remaining_tickets=8000, description='Masego blends jazz, R&B, and hip-hop in a genre-defying performance. Experience his unique style live at The O2 Arena.', image_url='static/img/event_7.png', user_id=user1.id)
    
    event8 = Event(title='Kokoroko Live', artist='Kokoroko', genre='Jazz', status='Sold Out', price=45.00, venue='Ronnie Scotts, London', date=date(2026, 6, 26), time=time(21, 30), total_tickets=300, remaining_tickets=0, description='Experience the vibrant sounds of Kokoroko at the iconic Ronnie Scotts Jazz Club. A night of Afrobeat and jazz fusion.', image_url='static/img/event_8.png', user_id=user1.id)
    
    event9 = Event(title='Smooth Jazz Summer Nights', artist='Smooth Jazz Collective', genre='Jazz', status='Open', price=70.00, venue='Blue Note Tokyo', date=date(2026, 8, 15), time=time(19, 30), total_tickets=500, remaining_tickets=120, description='Relax with smooth jazz at Tokyo\'s famous Blue Note venue. Featuring saxophone, piano, and smooth rhythms.', image_url='static/img/event_9.png', user_id=user1.id)
    
    event10 = Event(title='The World of Hans Zimmer', artist='Hans Zimmer', genre='Classical', status='Open', price=180.00, venue='The O2 Arena, London', date=date(2026, 10, 12), time=time(19, 0), total_tickets=20000, remaining_tickets=5000, description='Experience the epic music of Hans Zimmer live. Featuring music from blockbuster films like The Lion King, Inception, and Pirates of the Caribbean.', image_url='static/img/event_10.png', user_id=user1.id)
    
    event11 = Event(title='Tchaikovsky Spectacular', artist='London Symphony Orchestra', genre='Classical', status='Open', price=95.00, venue='Royal Albert Hall, London', date=date(2026, 9, 20), time=time(19, 30), total_tickets=5000, remaining_tickets=2000, description='The London Symphony Orchestra performs Tchaikovsky\'s greatest works including the 1812 Overture and Swan Lake.', image_url='static/img/event_11.png', user_id=user1.id)
    
    event12 = Event(title='Beethoven Chamber Music', artist='Chamber Ensemble London', genre='Classical', status='Open', price=55.00, venue='Wigmore Hall, London', date=date(2026, 9, 25), time=time(19, 30), total_tickets=500, remaining_tickets=80, description='An intimate evening of Beethoven\'s chamber music at the historic Wigmore Hall. Featuring string quartets and piano trios.', image_url='static/img/event_12.png', user_id=user1.id)

    db.session.add(event1)
    db.session.add(event2)
    db.session.add(event3)
    db.session.add(event4)
    db.session.add(event5)
    db.session.add(event6)
    db.session.add(event7)
    db.session.add(event8)
    db.session.add(event9)
    db.session.add(event10)
    db.session.add(event11)
    db.session.add(event12)
    db.session.commit()

    booking1 = Booking(quantity=2, price_at_booking=event1.price, status='Confirmed', user_id=user1.id, event_id=event1.id)
    booking2 = Booking(quantity=1, price_at_booking=event2.price, status='Confirmed', user_id=user1.id, event_id=event2.id)
    booking3 = Booking(quantity=4, price_at_booking=event10.price, status='Confirmed', user_id=user1.id, event_id=event10.id)

    db.session.add(booking1)
    db.session.add(booking2)
    db.session.add(booking3)
    db.session.commit()

    comment1 = Comment(content='Amazing performance! Lorde\'s vocals were incredible.', rating=5, user_id=user1.id, event_id=event1.id)
    comment2 = Comment(content='Lewis Capaldi sang his heart out. Truly moving.', rating=5, user_id=user1.id, event_id=event2.id)
    comment3 = Comment(content='Muse never disappoints. Best concert I\'ve seen this year!', rating=5, user_id=user1.id, event_id=event4.id)
    comment4 = Comment(content='Kokoroko was absolutely fantastic. Great energy!', rating=5, user_id=user1.id, event_id=event8.id)
    comment5 = Comment(content='Hans Zimmer\'s music is magical. The orchestra was brilliant.', rating=5, user_id=user1.id, event_id=event10.id)

    db.session.add(comment1)
    db.session.add(comment2)
    db.session.add(comment3)
    db.session.add(comment4)
    db.session.add(comment5)
    db.session.commit()

    print('Seed data inserted successfully!')
    print(f'Users: {User.query.count()}')
    print(f'Events: {Event.query.count()}')
    print(f'Bookings: {Booking.query.count()}')
    print(f'Comments: {Comment.query.count()}')
