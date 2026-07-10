import mysql.connector
from mysql.connector import Error

COLUMNS = "id, nome, email, birth_date, created_at"

def get_connection():
    return mysql.connector.connect(
        host='localhost',
        database='teste_miguel',
        user='root',
        password='romero'
    )

def connect_to_mysql():
    connection = None
    cursor = None
    db_name = None
    
    try:
        connection = get_connection()

        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            record = cursor.fetchone()
            if record:
                db_name = record[0]
                
    except Error as e:
        print(f"Ocorreu um erro ao conectar no banco MYSQL: {e}")
        
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            
    return db_name

def getAllUsers():
    connection = None
    cursor = None
    users = []
    
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(f"SELECT {COLUMNS} FROM usuarios ORDER BY id")
        users = cursor.fetchall()
        
    except Error as e:
        print(f"Erro ao listar usuários: {e}")
        
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            
    return users

def getUserByID(id):
    connection = None
    cursor = None
    user = None
    
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(f"SELECT {COLUMNS} FROM usuarios WHERE id = %s", (id,))
        user = cursor.fetchone()
        
    except Error as e:
        print(f"Erro ao consultar usuário: {e}")
        
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            
    return user

def createUser(nome, email, birth_date):
    connection = None
    cursor = None
    inserted_id = None
    
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO usuarios (nome, email, birth_date) VALUES (%s, %s, %s)",
            (nome, email, birth_date)
        )
        connection.commit()
        inserted_id = cursor.lastrowid
        
    except Error as e:
        print(f"Erro ao criar usuário: {e}")
        
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            
    return inserted_id

def updateUser(id, nome, email, birth_date):
    connection = None
    cursor = None
    rows_affected = 0
    
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE usuarios SET nome = %s, email = %s, birth_date = %s WHERE id = %s",
            (nome, email, birth_date, id)
        )
        connection.commit()
        rows_affected = cursor.rowcount
        
    except Error as e:
        print(f"Erro ao atualizar usuário: {e}")
        
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            
    return rows_affected

def deleteUser(id):
    connection = None
    cursor = None
    rows_affected = 0
    
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("DELETE FROM usuarios WHERE id = %s", (id,))
        connection.commit()
        rows_affected = cursor.rowcount
        
    except Error as e:
        print(f"Erro ao deletar usuário: {e}")
        
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            
    return rows_affected
