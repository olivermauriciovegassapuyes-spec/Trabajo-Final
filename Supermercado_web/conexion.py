
import psycopg2

try:
    conexion = psycopg2.connect(
        host="localhost",
        database="Supermercado_web",
        user="postgres",
        password="oliver2008.",
        port="5432"
    )

    print("¡Conexión exitosa con PostgreSQL!")

    conexion.close()

except Exception as error:
    print("Error al conectar:", error)
