import os


def check_database(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queries', 'database_check.sql')).read()

    cursor.execute(query)
    rows = cursor.fetchone()
    if rows[0] == 1:
        print("Database is working")
    else:
        print("Database is not working")


def create_tables(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queries', 'create_tables.sql')).read()
    print("Tables Created!")
    cursor.execute(query)


def populate_db(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queries', 'populate_db.sql')).read()
    print("Tables Populated!")
    cursor.execute(query)


def erase_db(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queries', 'erase_db.sql')).read()
    print("All data deleted!")
    cursor.execute(query)



def fetch_joao_house_consultas(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queries', 'fetch_joao_house_consultas.sql')).read()

    cursor.execute(query)
    rows = cursor.fetchall()
    print(rows)



def fetch_somente_dermatologistas(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queries', 'fetch_somente_dermatologistas.sql')).read()

    cursor.execute(query)
    rows = cursor.fetchall()
    print(rows)



def fetch_especialista_completo(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queries', 'fetch_especialista_completo.sql')).read()

    cursor.execute(query)
    rows = cursor.fetchall()
    print(rows)


def fetch_consultas_house_cardiologia(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queries', 'fetch_consultas_house_cardiologia.sql')).read()

    cursor.execute(query)
    rows = cursor.fetchall()
    print(rows)


def criar_indices(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queriesEP3', 'criar_indices.sql')).read()
    cursor.execute(query)

def droppar_indices(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queriesEP3', 'droppar_indices.sql')).read()
    cursor.execute(query)

def criar_tabela_nao_normalizada(conn):
    cursor = conn.cursor()
    query = open(os.path.join('queries', 'create_table_nao_normalizada.sql')).read()
    cursor.execute(query)

