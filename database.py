import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = "training.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create the table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS participants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            company TEXT,
            department TEXT,
            training_type TEXT,
            training_date DATE
        )
    ''')
    
    # Insert dummy data if table is empty
    cursor.execute("SELECT COUNT(*) FROM participants")
    if cursor.fetchone()[0] == 0:
        sample_data = [
            ("Alice Smith", "AeroCorp", "Engineering", "Initial", "2023-10-15"),
            ("Bob Jones", "SkyFly", "Maintenance", "Recurrent", "2023-11-20"),
            ("Charlie Brown", "AeroCorp", "Safety", "Security", "2023-12-05")
        ]
        cursor.executemany('''
            INSERT INTO participants (name, company, department, training_type, training_date)
            VALUES (?, ?, ?, ?, ?)
        ''', sample_data)
        conn.commit()
    
    conn.close()

def get_all_records():
    conn = sqlite3.connect(DB_NAME)
    # Return as a pandas dataframe for easy Streamlit integration
    df = pd.read_sql_query("SELECT * FROM participants", conn)
    conn.close()
    return df