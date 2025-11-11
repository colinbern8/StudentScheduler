import sqlite3

def setup_database():
    conn = sqlite3.connect('scheduler.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            type TEXT NOT NULL
        );
    ''')
    conn.commit()
    conn.close()
    print("Database setup complete.")

from datetime import datetime

def add_event(name, start_time, end_time, event_type):
    try:
        # Validate times
        start_dt = datetime.fromisoformat(start_time)
        end_dt = datetime.fromisoformat(end_time)
        if start_dt >= end_dt:
            raise ValueError("Start time must be before end time.")
        
        if check_conflict(start_time, end_time):
            raise ValueError("Conflict with existing event.")
        
        conn = sqlite3.connect('scheduler.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO events (name, start_time, end_time, type)
            VALUES (?, ?, ?, ?);
        ''', (name, start_time, end_time, event_type))
        conn.commit()
        conn.close()
        print("Event added successfully.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Database error: {e}")

def check_conflict(new_start, new_end):
    try:
        new_start_dt = datetime.fromisoformat(new_start)
        new_end_dt = datetime.fromisoformat(new_end)

        conn = sqlite3.connect('scheduler.db')
        cursor = conn.cursor()
        cursor.execute('SELECT start_time, end_time FROM events;')
        existing_events = cursor.fetchall()
        conn.close()

        for start, end in existing_events:
            existing_start = datetime.fromisoformat(start)
            existing_end = datetime.fromisoformat(end)
            if max(existing_start, new_start_dt) < min(existing_end, new_end_dt):
                return True # Conflict detected
            return False
    except Exception as e:
        print(f"Error checking conflict: {e}")
        return True  # Assume conflict on error to be safe

def get_all_events():
        conn = sqlite3.connect('scheduler.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM events;')
        events = cursor.fetchall()
        conn.close()
        return events

# Test the functions if running directly
if __name__ == "__main__":
    setup_database()
    # Example test: add an event
    add_event("Math Class", "2024-10-01T09:00", "2024-10-01T10:00", "Class")
    # Try adding a conflicting one
    add_event("Science Exam", "2024-10-01T10:30", "2024-10-01T12:00", "Exam")
    # Print all events
    print(get_all_events())