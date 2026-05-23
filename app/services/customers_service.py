from database.db import create_connection
from datetime import datetime
import sqlite3
from app.errors import InvalidDataError, CustomerNotFoundError
from database.queries import (insert_customer, 
                                get_customer_by_email, 
                                get_all_customers, 
                                get_customers_by_age, 
                                get_average_age, 
                                get_max_age, get_min_age, 
                                count_customers,
                                update_customer,
                                delete_customer)

def create_customer_service(data):
    if not data:
        raise InvalidDataError("No se enviaron datos")

    name = data.get("name")
    email = data.get("email")
    age = data.get("age")

    if not name or not email or age is None:
        raise InvalidDataError("Faltan campos obligatorios")

    try:
        age = int(age)
    except (ValueError, TypeError):
        raise InvalidDataError("La edad debe ser un número válido")

    if "@" not in email or "." not in email:
        raise InvalidDataError("Email inválido")

    signup_date = datetime.now().strftime("%Y-%m-%d")

    conn = create_connection()

    try:
        insert_customer(conn, name, email, age, signup_date)
    except sqlite3.IntegrityError:
        raise InvalidDataError("El email ya existe")
    finally:
        conn.close()

    return {
        "message": "Cliente creado correctamente",
        "customer": {
            "name": name,
            "email": email,
            "age": age,
            "signup_date": signup_date
        }
    }

def get_customer_by_email_service(email):
    conn = create_connection()

    try:
        customer = get_customer_by_email(conn, email)
    finally:
        conn.close()

    if not customer:
        raise CustomerNotFoundError("Cliente no encontrado")

    return customer

def get_all_customers_service(
    page,
    limit,
    sort,
    order,
    name,
    min_age,
    max_age
):
    
    conn = create_connection()

    offset = (page - 1) * limit

    customers = get_all_customers(
    conn,
    limit,
    offset,
    sort,
    order,
    name,
    min_age,
    max_age
)
    customers = [dict(c) for c in customers]
    total = count_customers(conn)

    conn.close()

    return {
        "data": customers,
        "total": total,
        "page": page,
        "per_page": limit
    }

def get_customers_by_age_service(age):
    conn = create_connection()

    try:
        customers = get_customers_by_age(conn, age)
    finally:
        conn.close()

    if not customers:
        raise CustomerNotFoundError("No hay clientes con esa edad")
    
    return [dict(c) for c in customers]

def get_stats_service():
    conn = create_connection()

    try:
        total = count_customers(conn) or 0
        average = get_average_age(conn) or 0
        mx = get_max_age(conn) or 0
        mn = get_min_age(conn) or 0
    finally:
        conn.close()

    return {
        "total_customers": total,
        "average_age": average,
        "max_age": mx,
        "min_age": mn
    }

def update_customer_service(customer_id, data):
    conn = create_connection()

    name = data.get("name")
    email = data.get("email")
    age = data.get("age")

    if not name or not email or not age:
        raise InvalidDataError("Todos los campos son obligatorios")
    
    updated_rows = update_customer(
        conn,
        customer_id,
        name,
        email,
        age
    )

    if updated_rows == 0:
        raise CustomerNotFoundError("Cliente no encontrado")
    
    conn.close()

    return {
        "message": "Cliente actualizado correctamente"
    }

def delete_customer_service(customer_id):
    conn = create_connection()

    deleted_rows = delete_customer(conn, customer_id)

    conn.close()

    if deleted_rows == 0:
        raise CustomerNotFoundError("Customer not found")

    return {
        "message": "Customer deleted successfully"
    }