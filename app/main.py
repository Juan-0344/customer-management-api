from app.loader import load_customers
from app.cleaner import clean_customers
from database.db import create_connection, create_table, insert_customers
from database.queries import count_customers, get_all_customers, get_customers_by_age, get_customer_by_email,get_average_age, get_max_age, get_min_age
from tabulate import tabulate

def main():
    print("\n" + "="*50)
    print("📥 Cargando datos...")
    
    df = load_customers("data/customers.csv")

    if df is not None:
        print("="*50)
        print("✅ Datos cargados correctamente")
        print("="*50)
        print(f"Registros cargados: {len(df)}")
        print("="*50)
        print(df)
    
    df_clean = clean_customers(df)
    print("\n" + "="*50)
    print("🧼 Datos limpios:")
    print("="*50)
    print(f"Registros después de limpieza: {len(df_clean)}")
    print("="*50)
    print(df_clean)

    conn = create_connection()

    if conn:
        # Crear tabla
        create_table(conn)
        print("\n" + "="*50)
        print("✅ Tabla verificada/creada correctamente.")

        # Insertar datos

        insert_customers(conn, df_clean)
        print("="*50)
        print("✅ Datos insertados correctamente en la base.")
        print("="*50)

        # Cerrar conexión

        print("\n" + "="*50)
        print("📊 Consultas a la base de datos")
        

        total = count_customers(conn)
        print("="*50)
        print(f"Total de clientes: {total}")
        print("="*50)

        clientes = get_all_customers(conn)

        headers = ["ID", "NAME", "EMAIL", "AGE", "SIGNUP_DATE"]

        table = [
            [c["id"], c["name"], c["email"], c["age"], c["signup_date"]]
            for c in clientes
        ]

        print(tabulate(table, headers=headers, tablefmt="grid"))

        print("\n" + "="*50)
        print("👥 Clientes mayores o iguales a 25 años:")
        print("="*50)

        clientes_edad = get_customers_by_age(conn, 25)

        for cliente in clientes_edad:
            print(f"{cliente['name']} | Edad: {cliente['age']}")

        print("\n" + "="*50)
        print("🔎 Buscar cliente por email:")
        print("="*50)

        cliente = get_customer_by_email(conn, "maria@email.com")

        if cliente:
            print(f"{cliente['name']} | Email: {cliente['email']}")
        else:
            print("❌ Cliente no encontrado")

        print("\n" + "="*50)
        print("📊 Estadísticas:")
        print("="*50)

        avg_age = get_average_age(conn)
        print(f"Edad promedio: {avg_age:.2f}")

        max_age = get_max_age(conn)
        print(f"Edad máxima: {max_age}")

        min_age = get_min_age(conn)
        print(f"Edad mínima: {min_age}")

        print(df.dtypes)
    
        conn.close()

        print("🔒 Conexión cerrada correctamente.")


    

if __name__ == "__main__":
    main()

