from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

app.secret_key = 'cmpe131_prototype_secret' 

# Hardcoded Listing Data (No Database)
LISTINGS = [
    {'id': 101, 'title': 'Cristhians Mountain Cabin', 'location': 'South Lake Tahoe, CA', 'price': '$150/night',
     'description': 'A rustic cabin with a fireplace and stunning views. Great for a quick getaway.'},
    {'id': 102, 'title': 'Cristhians Downtown Hotel ', 'location': 'San Jose, CA', 'price': '$120/night',
     'description': 'Modern rooms in the heart of downtown, close to restaurants and public transit.'},
    {'id': 103, 'title': 'Cristhians Beachfront Bungalow', 'location': 'Santa Cruz, CA', 'price': '$220/night',
     'description': 'Direct access to the beach !'}
]

# Home Page / Listings Grid 
@app.route('/')
def index():
    return render_template('index.html', listings=LISTINGS)

# Listing Detail 
@app.route('/listing/<int:listing_id>')
def detail(listing_id):
    listing = next((l for l in LISTINGS if l['id'] == listing_id), None)
    if listing is None:
        return "Listing not found", 404

    # Booking Form Handling 
    if request.args.get('check_in'):
        print(f"--- BOOKING SIMULATED ---")
        print(f"Listing: {listing['title']}")
        print(f"Dates: {request.args.get('check_in')} to {request.args.get('check_out')}")
        print(f"Guests: {request.args.get('guests')}")
        return redirect(url_for('dashboard', booking_success=True))

    return render_template('detail.html', listing=listing)

# Mock Login 
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        if username:
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('dashboard'))
        return render_template('login.html', error='Please enter a username.')
    return render_template('login.html')

# User Dashboard 
@app.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    username = session.get('username', 'Guest')
    booking_success = request.args.get('booking_success', False)
    
    # Placeholder Booking Data
    user_bookings = [
        {'id': 5001, 'listing': 'Cozy Mountain Cabin', 'dates': '11/10/2025 - 11/15/2025'}
    ]

    return render_template('dashboard.html', username=username, bookings=user_bookings, booking_success=booking_success)

# Logout 
@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('username', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)