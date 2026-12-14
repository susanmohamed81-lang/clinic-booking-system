import sqlite3

def init_db():
    conn = sqlite3.connect('clinic.db')
    cursor = conn.cursor()

    # Create patients table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    ''')

    # Create appointments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            doctor TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            status TEXT DEFAULT 'Booked',
            FOREIGN KEY (patient_id) REFERENCES patients(id)
        )
    ''')

    # Create waiting list table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS waiting_list (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            doctor TEXT NOT NULL,
            date_joined TEXT NOT NULL,
            status TEXT DEFAULT 'Waiting',
            FOREIGN KEY (patient_id) REFERENCES patients(id)
        )
    ''')

    # Create doctors table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            specialization TEXT NOT NULL
        )
    ''')

    # Save changes
    conn.commit()

    # Close connection
    conn.close()

    print("Database created successfully!")

if __name__ == '__main__':
    init_db()