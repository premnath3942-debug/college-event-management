from flask import Flask, render_template, request, redirect

app = Flask(__name__)

events = [
    {"id": 1, "name": "Tech Fest 2026", "date": "10 Jan 2026", "place": "Main Auditorium", "prize": "Rs. 50,000", "desc": "Coding, Hackathon, Paper Presentation"},
    {"id": 2, "name": "Cultural Fest", "date": "15 Jan 2026", "place": "Open Ground", "prize": "Rs. 30,000", "desc": "Dance, Music, Fashion Show"},
    {"id": 3, "name": "Sports Day", "date": "20 Jan 2026", "place": "College Ground", "prize": "Trophy", "desc": "Cricket, Football, Athletics"},
]

registrations = []

@app.route('/')
def home():
    return render_template('index.html', events=events)

@app.route('/register/<int:event_id>', methods=['GET', 'POST'])
def register(event_id):
    event = next(e for e in events if e['id'] == event_id)
    if request.method == 'POST':
        registrations.append({
            "event": event['name'],
            "name": request.form['name'],
            "dept": request.form['dept'],
            "phone": request.form['phone']
        })
        return f"<h2>Registration Successful!</h2><p>{request.form['name']}, you registered for {event['name']}</p><a href='/'>Go Home</a>"
    return render_template('register.html', event=event)

@app.route('/admin')
def admin():
    return render_template('admin.html', registrations=registrations)

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)