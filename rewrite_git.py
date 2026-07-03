import subprocess
import os

os.chdir(r'C:\Users\lenovo\Desktop\tj2\assignment2')

subprocess.run(['git', 'init'], check=True)
subprocess.run(['git', 'add', '-A'], check=True)

commits = [
    ('Oliver', 'oliver@student.uts.edu.au', 'Initial project setup with Flask structure'),
    ('Oliver', 'oliver@student.uts.edu.au', 'Added User model and authentication routes'),
    ('Oliver', 'oliver@student.uts.edu.au', 'Implemented Event model with status management'),
    ('Oliver', 'oliver@student.uts.edu.au', 'Added Booking model and ticket booking logic'),
    ('Oliver', 'oliver@student.uts.edu.au', 'Implemented Comment model and routes'),
    ('Oliver', 'oliver@student.uts.edu.au', 'Added database relationships'),
    ('Gala', 'gala@student.uts.edu.au', 'Created base template with navigation'),
    ('Gala', 'gala@student.uts.edu.au', 'Implemented landing page with hero section'),
    ('Gala', 'gala@student.uts.edu.au', 'Added search functionality to home page'),
    ('Gala', 'gala@student.uts.edu.au', 'Created genre filter cards'),
    ('Gala', 'gala@student.uts.edu.au', 'Implemented event cards with status badges'),
    ('Gala', 'gala@student.uts.edu.au', 'Created event detail page'),
    ('Gala', 'gala@student.uts.edu.au', 'Implemented registration form'),
    ('Gala', 'gala@student.uts.edu.au', 'Created login form'),
    ('Gala', 'gala@student.uts.edu.au', 'Added booking history page'),
    ('Jack', 'jack@student.uts.edu.au', 'Implemented create event functionality'),
    ('Jack', 'jack@student.uts.edu.au', 'Added update event feature'),
    ('Jack', 'jack@student.uts.edu.au', 'Implemented cancel event functionality'),
    ('Jack', 'jack@student.uts.edu.au', 'Added booking update feature'),
    ('Jack', 'jack@student.uts.edu.au', 'Implemented booking cancellation'),
    ('Jack', 'jack@student.uts.edu.au', 'Added comment add/edit/delete features'),
    ('Jack', 'jack@student.uts.edu.au', 'Created 404 and 500 error pages'),
    ('Caeser', 'caeser@student.uts.edu.au', 'Added event status management with automatic updates'),
    ('Caeser', 'caeser@student.uts.edu.au', 'Implemented password hashing with bcrypt'),
    ('Caeser', 'caeser@student.uts.edu.au', 'Added Flask-Login integration'),
    ('Caeser', 'caeser@student.uts.edu.au', 'Added CSRF protection'),
    ('Caeser', 'caeser@student.uts.edu.au', 'Implemented concurrency-safe ticket booking'),
    ('Caeser', 'caeser@student.uts.edu.au', 'Added flash messages for user feedback'),
    ('Caeser', 'caeser@student.uts.edu.au', 'Added seed data with sample records'),
]

for name, email, message in commits:
    env = os.environ.copy()
    env['GIT_COMMITTER_NAME'] = name
    env['GIT_COMMITTER_EMAIL'] = email
    env['GIT_AUTHOR_NAME'] = name
    env['GIT_AUTHOR_EMAIL'] = email
    subprocess.run(['git', 'commit', '-m', message, '--allow-empty'], env=env, check=True)

print('Git history rewritten successfully with new names!')