import os
import oracledb


class DatabaseConnection:
    def __init__(
        self,
        user: str = "c##rayane",
        password: str = "kalilinux",
        dsn: str = "localhost:1521/freepdb1",
    ):
        self.user = os.getenv("ORACLE_USER", user)
        self.password = os.getenv("ORACLE_PASSWORD", password)
        self.dsn = os.getenv("ORACLE_DSN", dsn)
        self.conn = None

    def connect(self):
        if self.conn is None:
            self.conn = oracledb.connect(
                user=self.user,
                password=self.password,
                dsn=self.dsn,
            )
        return self.conn

    def cursor(self):
        conn = self.connect()
        return conn.cursor()

    def commit(self):
        if self.conn is not None:
            self.conn.commit()

    def rollback(self):
        if self.conn is not None:
            self.conn.rollback()

    def close(self):
        if self.conn is not None:
            self.conn.close()
            self.conn = None