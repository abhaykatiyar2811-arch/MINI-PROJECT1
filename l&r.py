# #%%
# import mysql.connector

# # Database connection
# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="test1234",
#     database="user_system"
# )

# cursor = db.cursor()
# #%%
# def register_user():
#     name = input("Enter name: ")
#     email = input("Enter email: ")
#     password = input("Enter password: ")

#     sql = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
#     values = (name, email, password)

#     try:
#         cursor.execute(sql, values)
#         db.commit()
#         print("✅ Registration successful")
#     except:
#         print("❌ Email already exists")

# def login_user():
#     email = input("Enter email: ")
#     password = input("Enter password: ")

#     sql = "SELECT * FROM users WHERE email=%s AND password=%s"
#     values = (email, password)

#     cursor.execute(sql, values)
#     result = cursor.fetchone()

#     if result:
#         print("✅ Login successful. Welcome!")
#     else:
#         print("❌ Invalid email or password")

# while True:
#     print("\n1. Register")
#     print("2. Login")
#     print("3. Exit")

#     choice = input("Choose option: ")

#     if choice == "1":
#         register_user()
#     elif choice == "2":
#         login_user()
#     elif choice == "3":
#         break
#     else:
#         print("Invalid choice")
# cursor.close()



# %%
import mysql.connector

# Database connection (update with your own credentials)
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="test1234",
    database="user_system"
)
cursor = db.cursor()
#%%
def register_user():
    name = input("Enter name: ").strip()
    email = input("Enter email: ").strip()
    password = input("Enter password: ").strip()

    # Check if all fields are filled
    if not name or not email or not password:
        print("❌ Please enter all details (name, email, password)")
        return  # Stop function here, no insert

    sql = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
    values = (name, email, password)

    try:
        cursor.execute(sql, values)
        db.commit()
        print("✅ Registration successful")
    except mysql.connector.IntegrityError:
        print("❌ Email already exists")

def login_user():
    email = input("Enter email: ").strip()
    password = input("Enter password: ").strip()

    sql = "SELECT * FROM users WHERE email=%s AND password=%s"
    values = (email, password)

    cursor.execute(sql, values)
    result = cursor.fetchone()

    if result:
        print("✅ Login successful. Welcome!")
    else:
        print("❌ Invalid email or password")

# Main loop
while True:
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        register_user()
    elif choice == "2":
        login_user()
    elif choice == "3":
        break
    else:
        print("Invalid choice")

cursor.close()
db.close()
# %%
