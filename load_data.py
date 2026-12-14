import bcrypt
from pathlib import Path
import sqlite3



USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"

DB_PATH = Path(__file__).parent / "DATA" / "app.db"

def hash_password(password):
    password_bytes = password.encode('utf-8')
    generate_salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, generate_salt)
    return hashed.decode('utf-8')


    

def connect_database (PATH=DB_PATH):
    '''Connect to the SQLite database and return the connection object'''
    conn = sqlite3.connect(PATH)
    return conn

def create_users_table(conn):
    """Create the users table in the database if it doesn't exist."""
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users
                      (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT NOT NULL UNIQUE, password_hash TEXT)''')
    conn.commit()
 
def add_user(conn,username: str, password_hash: str):
    conn.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
    conn.commit()


def register_user(conn, username, password):
    hash_p = hash_password(password)
    add_user(conn, username, hash_p)
    print('User added') 




if __name__ == "__main__":
    conn = connect_database(DB_PATH)
    create_users_table(conn)
    while True:
        choice = input("Enter: (1) Register a new user or (2) Login: or (3) Exit: ")
        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            register_user(conn, username, password)
        elif choice == "2":
            pass
            registered_username = input("Enter the username")
            registered_password = input("Enter the password: ")
        elif choice == "3":
            print("Exiting the program.")
            break

    #register_user(conn, 'Anna29', 'Magic123')

    coursor = conn.cursor()
    print(coursor.execute("SELECT * from users").fetchall())