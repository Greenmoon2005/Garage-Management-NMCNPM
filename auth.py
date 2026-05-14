from database import get_connection

def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        SELECT users.username, roles.name, users.status 
        FROM users 
        JOIN roles ON users.role_id = roles.id 
        WHERE username=? AND password=?
    """
    cursor.execute(query, (username, password))
    user = cursor.fetchone()
    conn.close()
    return user

def update_user_status(user_id, new_status):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET status=? WHERE id=?", (new_status, user_id))
    conn.commit()
    conn.close()

def get_all_users():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT users.id, users.username, roles.name, users.status 
        FROM users 
        JOIN roles ON users.role_id = roles.id
    """)
    users = cursor.fetchall()
    conn.close()
    return users
