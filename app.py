from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'hotel-secret-key-2024'

# Sample data
rooms = [
    {"id": 1, "number": "101", "type": "Single", "price": 100, "available": True},
    {"id": 2, "number": "102", "type": "Double", "price": 150, "available": True},
    {"id": 3, "number": "103", "type": "Suite", "price": 300, "available": False},
    {"id": 4, "number": "201", "type": "Single", "price": 100, "available": True},
    {"id": 5, "number": "202", "type": "Double", "price": 150, "available": True},
]

bookings = [
    {
        "id": 1, 
        "guest_name": "John Doe", 
        "room_number": "103", 
        "room_type": "Suite",
        "check_in": "2024-01-15", 
        "check_out": "2024-01-18",
        "total_price": 900,
        "status": "Confirmed"
    }
]

@app.route('/')
def index():
    # Calculate statistics
    total_rooms = len(rooms)
    available_rooms = len([room for room in rooms if room['available']])
    occupied_rooms = total_rooms - available_rooms
    total_bookings = len(bookings)
    
    return render_template('index.html', 
                         total_rooms=total_rooms,
                         available_rooms=available_rooms,
                         occupied_rooms=occupied_rooms,
                         total_bookings=total_bookings,
                         rooms=rooms[:3],
                         bookings=bookings[:3])

@app.route('/add-booking', methods=['GET', 'POST'])
def add_booking():
    available_rooms = [room for room in rooms if room['available']]
    
    if request.method == 'POST':
        try:
            guest_name = request.form['guest_name']
            room_id = int(request.form['room_id'])
            check_in = request.form['check_in']
            check_out = request.form['check_out']
            
            # Find the selected room
            selected_room = next((room for room in rooms if room['id'] == room_id), None)
            
            if not selected_room:
                flash('Room not found!', 'error')
                return redirect(url_for('add_booking'))
            
            if not selected_room['available']:
                flash('Room is not available!', 'error')
                return redirect(url_for('add_booking'))
            
            # Calculate total price
            check_in_date = datetime.strptime(check_in, '%Y-%m-%d')
            check_out_date = datetime.strptime(check_out, '%Y-%m-%d')
            nights = (check_out_date - check_in_date).days
            total_price = nights * selected_room['price']
            
            # Create new booking
            new_booking = {
                "id": len(bookings) + 1,
                "guest_name": guest_name,
                "room_number": selected_room['number'],
                "room_type": selected_room['type'],
                "check_in": check_in,
                "check_out": check_out,
                "total_price": total_price,
                "status": "Confirmed"
            }
            
            bookings.append(new_booking)
            
            # Mark room as occupied
            selected_room['available'] = False
            
            flash(f'Booking confirmed for {guest_name}! Total: ${total_price}', 'success')
            return redirect(url_for('index'))
            
        except Exception as e:
            flash(f'Error creating booking: {str(e)}', 'error')
    
    return render_template('add_booking.html', available_rooms=available_rooms)

@app.route('/view-bookings')
def view_bookings():
    return render_template('view_bookings.html', bookings=bookings)

@app.route('/room-management')
def room_management():
    return render_template('room_management.html', rooms=rooms)

@app.route('/check-out/<int:booking_id>')
def check_out(booking_id):
    booking = next((b for b in bookings if b['id'] == booking_id), None)
    
    if booking:
        # Find the room and mark it as available
        room = next((r for r in rooms if r['number'] == booking['room_number']), None)
        if room:
            room['available'] = True
        
        # Update booking status
        booking['status'] = 'Checked-Out'
        flash(f'Guest {booking["guest_name"]} checked out successfully!', 'success')
    
    return redirect(url_for('view_bookings'))

@app.route('/cancel-booking/<int:booking_id>')
def cancel_booking(booking_id):
    booking = next((b for b in bookings if b['id'] == booking_id), None)
    
    if booking and booking['status'] == 'Confirmed':
        # Find the room and mark it as available
        room = next((r for r in rooms if r['number'] == booking['room_number']), None)
        if room:
            room['available'] = True
        
        # Remove booking
        bookings.remove(booking)
        flash('Booking cancelled successfully!', 'success')
    
    return redirect(url_for('view_bookings'))

if __name__ == '__main__':
    app.run(debug=True)