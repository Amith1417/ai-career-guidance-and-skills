import mysql.connector
from mysql.connector import Error
from config import Config

def get_db_connection():
    """Establishes a connection to the database."""
    try:
        connection = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def init_db():
    """Initializes the database by running schema instructions."""
    conn = get_db_connection()
    if conn is None:
        # Try connecting without db to create it
        try:
             conn = mysql.connector.connect(
                host=Config.DB_HOST,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD
            )
             cursor = conn.cursor()
             cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.DB_NAME}")
             print("Database created or already exists.")
             conn.close()
             conn = get_db_connection()
        except Error as e:
            print(f"Critical Error: {e}")
            return

    if conn:
        cursor = conn.cursor()
        # Read schema.sql
        try:
            with open('database/schema.sql', 'r') as f:
                schema_sql = f.read()
            # Execute multiple statements
            for result in cursor.execute(schema_sql, multi=True):
                pass
            print("Database schema initialized successfully.")
            
            # Check if careers table is empty, if so, seed data
            cursor.execute("SELECT COUNT(*) FROM careers")
            if cursor.fetchone()[0] == 0:
                 with open('database/seed_data.sql', 'r') as f:
                    seed_sql = f.read()
                 for result in cursor.execute(seed_sql, multi=True):
                    pass
                 print("Seed data inserted.")
                 
            conn.commit()
        except Exception as e:
            print(f"Error initializing DB: {e}")
        finally:
            cursor.close()
            conn.close()

if __name__ == '__main__':
    init_db()
