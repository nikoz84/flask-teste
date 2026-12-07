from contextlib import contextmanager

import mysql.connector
from mysql.connector import Error

from app.config import DatabaseConfig


class MySQLDatabase:
    def __init__(self, config: DatabaseConfig):
        self._config = config

    @contextmanager
    def cursor(self, *, dictionary: bool = False, commit: bool = False):
        """Abre conexão e cursor, faz commit se pedido e sempre fecha ambos."""
        connection = mysql.connector.connect(
            host=self._config.host,
            database=self._config.database,
            user=self._config.user,
            password=self._config.password,
        )
        try:
            cursor = connection.cursor(dictionary=dictionary)
            try:
                yield cursor
                if commit:
                    connection.commit()
            finally:
                cursor.close()
        finally:
            connection.close()

    def current_database(self) -> str | None:
        """Nome do banco conectado, ou None se a conexão falhar."""
        try:
            with self.cursor() as cursor:
                cursor.execute("SELECT DATABASE();")
                record = cursor.fetchone()
                return record[0] if record else None
        except Error:
            return None
