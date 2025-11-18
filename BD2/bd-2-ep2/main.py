import queriesEP2, queriesEP3, popular_banco
import mysql.connector

def connect_to_database():
    print("Starting connection to database.")
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="password",
        database="bd2"
    )
    print("Everything set!")
    return conn

def popular_banco_aleatoriamente(conn, n):
    popular_banco.insert_random_pacientes(conn, n)
    popular_banco.generate_random_consultas(conn, n)

if __name__ == "__main__":
    
    conn = connect_to_database()

    print("Populando...")
    popular_banco_aleatoriamente(conn, 100)
    #queriesEP2.criar_indices(conn)

    conn.close()
