import sqlite3
import logging
from datetime import datetime

# Define where the database file will live
DB_NAME = "data/nairalife.db"

def get_db_connection():
    """Establishes a connection to the SQLite database."""
    try:
        conn = sqlite3.connect(DB_NAME)
        return conn
    except sqlite3.Error as e:
        logging.error(f"Database connection failed: {e}")
        return None

def init_db():
    """Creates the necessary tables if they don't exist."""
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        # Create the 'prices' table
        # We store: What, How Much, From Where, and When.
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS prices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item TEXT NOT NULL,
                price INTEGER NOT NULL,
                source TEXT,
                date TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()
        logging.info("Database initialized successfully.")

def save_price(item: str, price: int, source: str):
    """Saves a single price record to the database."""
    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            # Get today's date in YYYY-MM-DD format
            today = datetime.now().strftime("%Y-%m-%d")
            
            # The SQL Command to insert data
            cursor.execute("""
                INSERT INTO prices (item, price, source, date)
                VALUES (?, ?, ?, ?)
            """, (item, price, source, today))
            
            conn.commit()
            logging.info(f"Saved to DB: {item} - NGN{price}")
        except sqlite3.Error as e:
            logging.error(f"Failed to save data: {e}")
        finally:
            conn.close()