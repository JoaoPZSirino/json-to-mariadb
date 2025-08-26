import mariadb
import sys

def get_connection():
    # Connect to MariaDB Platform
    try:
        conn = mariadb.connect(
            user="dbeaver",
            password="123",
            host="localhost",
            port=3306,
            database="teste"
        )
        return conn
    except mariadb.Error as e:
        print(f"Erro ao conectar ao MariaDB: {e}")
        sys.exit(1)