#%%
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="test1234",
        database="user_system"
    )

def register_user(name, email, password):
    db = get_connection()
    cursor = db.cursor()

    try:
        sql = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
        cursor.execute(sql, (name, email, password))
        db.commit()
        return True
    except mysql.connector.IntegrityError:
        return False
    finally:
        cursor.close()
        db.close()

def login_user(email, password):
    db = get_connection()
    cursor = db.cursor()

    sql = "SELECT * FROM users WHERE email=%s AND password=%s"
    cursor.execute(sql, (email, password))
    user = cursor.fetchone()

    cursor.close()
    db.close()
    return user

# %%
