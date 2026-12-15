import sqlite3


def find_by_email(email):
    conn = sqlite3.connect("shop.db")
    try:
        cur = conn.cursor()
        cur.execute("SELECT id FROM users WHERE email = '" + email + "'")
        return cur.fetchone()
    finally:
        conn.close()
