# GCABS Gynecology Clinic Appointment Booking System

A web app for booking clinic appointments.

## Features
- Patient registration and login
- Book, reschedule and cancel appointments
- Waiting list
- Doctor login and dashboard

## Built with
- Front end: HTML and CSS (`templates/`)
- Back end: Python and Flask (`app.py`)
- Database: SQLite (`database.py`)

## How to run
1. `pip install flask`
2. `python app.py`
3. Open http://127.0.0.1:5000

The database is created on first run. Doctor accounts must be added to the `doctors` table manually.

## Future improvements
- Hash passwords
- Check that users can only change their own appointments
- Move the secret key to an environment variable
