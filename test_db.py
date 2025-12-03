"""
Test connection to PostgreSQL database using psycopg2.
"""

import psycopg2

try:
    conn = psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="mysecretpassword",
        host="localhost",
        port=5433
    )
    print("Successfully connected to the database!")
    conn.close()
except psycopg2.OperationalError as e:
    print("Connection error:", e)
