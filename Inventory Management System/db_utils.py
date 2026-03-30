import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ims.db")


def get_connection():
    """
    Create and return a database connection
    """
    return sqlite3.connect(DB_PATH)


def fetch_all(query, params=()):
    """
    Execute SELECT query and return all results
    """
    con = get_connection()
    cur = con.cursor()
    cur.execute(query, params)
    rows = cur.fetchall()
    con.close()
    return rows


def fetch_one(query, params=()):
    """
    Execute SELECT query and return single result
    """
    con = get_connection()
    cur = con.cursor()
    cur.execute(query, params)
    row = cur.fetchone()
    con.close()
    return row


def execute(query, params=(), commit=False):
    """
    Execute INSERT / UPDATE / DELETE
    """
    con = get_connection()
    cur = con.cursor()
    cur.execute(query, params)
    
    if commit:
        con.commit()
    
    con.close()