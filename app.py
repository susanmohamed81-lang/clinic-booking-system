from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from database import init_db

app = Flask(__name__)
app.secret_key = 'clinic2026'

init_db()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        password = request.form['password']
        conn = sqlite3.connect('clinic.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO patients (name, email, phone, password) VALUES (?, ?, ?, ?)',
        (name, email, phone, password))
        conn.commit()
        conn.close()
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        conn = sqlite3.connect('clinic.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM patients WHERE email=? AND password=?',
        (email, password))
        patient = cursor.fetchone()
        conn.close()
        if patient:
            session['patient_id'] = patient[0]
            session['patient_name'] = patient[1]
            return redirect(url_for('dashboard'))
        else:
            error = 'Wrong email or password!'
    return render_template('login.html', error=error)

@app.route('/dashboard')
def dashboard():
    if 'patient_id' not in session:
        return redirect(url_for('login'))
    name = session.get('patient_name', 'Patient')
    return render_template('dashboard.html', name=name)

@app.route('/doctors')
def doctors():
    if 'patient_id' not in session:
        return redirect(url_for('login'))
    return render_template('doctors.html')

@app.route('/book', methods=['GET', 'POST'])
def book():
    if 'patient_id' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        doctor = request.form['doctor']
        date = request.form['date']
        time = request.form['time']
        patient_id = session.get('patient_id')
        conn = sqlite3.connect('clinic.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO appointments (patient_id, doctor, date, time, status) VALUES (?, ?, ?, ?, ?)',
        (patient_id, doctor, date, time, 'Booked'))
        conn.commit()
        conn.close()
        return redirect(url_for('appointments'))
    return render_template('book.html')

@app.route('/appointments')
def appointments():
    if 'patient_id' not in session:
        return redirect(url_for('login'))
    patient_id = session.get('patient_id')
    conn = sqlite3.connect('clinic.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM appointments WHERE patient_id=?', (patient_id,))
    appointments = cursor.fetchall()
    conn.close()
    return render_template('appointments.html', appointments=appointments)

@app.route('/cancel/<int:id>')
def cancel(id):
    conn = sqlite3.connect('clinic.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE appointments SET status=? WHERE id=?',
    ('Cancelled', id))
    conn.commit()
    conn.close()
    return redirect(url_for('appointments'))

@app.route('/reschedule/<int:id>', methods=['GET', 'POST'])
def reschedule(id):
    if 'patient_id' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        new_date = request.form['date']
        new_time = request.form['time']
        conn = sqlite3.connect('clinic.db')
        cursor = conn.cursor()
        cursor.execute('UPDATE appointments SET date=?, time=? WHERE id=?',
        (new_date, new_time, id))
        conn.commit()
        conn.close()
        return redirect(url_for('appointments'))
    return render_template('reschedule.html')

@app.route('/waitinglist', methods=['GET', 'POST'])
def waitinglist():
    if 'patient_id' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        doctor = request.form['doctor']
        patient_id = session.get('patient_id')
        from datetime import date
        date_joined = date.today().strftime('%Y-%m-%d')
        conn = sqlite3.connect('clinic.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO waiting_list (patient_id, doctor, date_joined) VALUES (?, ?, ?)',
        (patient_id, doctor, date_joined))
        conn.commit()
        conn.close()
        return redirect(url_for('waitinglist'))
    patient_id = session.get('patient_id')
    conn = sqlite3.connect('clinic.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM waiting_list WHERE patient_id=?', (patient_id,))
    waiting = cursor.fetchall()
    conn.close()
    return render_template('waitinglist.html', waiting=waiting)

@app.route('/doctor/login', methods=['GET', 'POST'])
def doctor_login():
    error = None
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        conn = sqlite3.connect('clinic.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM doctors WHERE email=? AND password=?',
        (email, password))
        doctor = cursor.fetchone()
        conn.close()
        if doctor:
            session['doctor_id'] = doctor[0]
            session['doctor_name'] = doctor[1]
            return redirect(url_for('doctor_dashboard'))
        else:
            error = 'Wrong email or password!'
    return render_template('doctor_login.html', error=error)

@app.route('/doctor/dashboard')
def doctor_dashboard():
    if 'doctor_id' not in session:
        return redirect(url_for('doctor_login'))
    doctor_name = session.get('doctor_name')
    conn = sqlite3.connect('clinic.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM appointments WHERE doctor=?', (doctor_name,))
    appointments = cursor.fetchall()
    conn.close()
    return render_template('doctor_dashboard.html',
    doctor_name=doctor_name, appointments=appointments)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)