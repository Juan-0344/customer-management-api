def count_customers(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM customers")
    return cursor.fetchone()[0]

def get_all_customers(
    conn, 
    limit, 
    offset, 
    sort="id", 
    order="asc", 
    name=None,
    min_age=None,
    max_age=None):
    cursor = conn.cursor()

    valid_columns = ["id", "name", "email", "age"]
    if sort not in valid_columns:
        sort = "id"

    if order.lower() not in ["asc", "desc"]:
        order = "asc"

    query = "SELECT * FROM customers WHERE 1=1"
    params = []

    if name:
        query += " AND name LIKE ?"
        params.append(f"%{name}%")

    if min_age:
        query += " AND age >= ?"
        params.append(min_age)
    
    if max_age:
        query += " AND age <= ?"
        params.append(max_age)
    
    query += f" ORDER BY {sort} {order.upper()}"

    query += " LIMIT ? OFFSET ?"
    params.extend([limit, offset])

    cursor.execute(query, params)
    return cursor.fetchall()

def get_customers_by_age(conn, age):
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM customers WHERE age >= ?",
        (age,)
    )
    return cursor.fetchall()

def get_customer_by_email(conn, email):
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM customers WHERE email = ?",
        (email,)
    )

    return cursor.fetchone()

def get_average_age(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT AVG(age) FROM customers")
    result = cursor.fetchone()
    return result[0]

def get_max_age(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT MAX(age) FROM customers")
    result = cursor.fetchone()
    return result[0]

def get_min_age(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT MIN(age) FROM customers")
    result = cursor.fetchone()
    return result[0]

def insert_customer(conn, name, email, age, signup_date):
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO customers (name, email, age, signup_date) VALUES (?, ?, ?, ?)",
        (name, email, age, signup_date)
    )
    conn.commit()

def update_customer(conn, customer_id, name, email, age):
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE customers
        SET name = ?, email = ?, age = ?
        WHERE id = ?
    """, (name, email, age, customer_id))

    conn.commit()

    return cursor.rowcount()

def delete_customer(conn, customer_id):
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM customers WHERE id = ?",
        (customer_id,)
    )

    conn.commit()

    return cursor.rowcount