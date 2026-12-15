import os
import oracledb


class DatabaseConnection:
    """Gere la connexion et les transactions avec la base de donnees Oracle."""

    def __init__(
        self,
        user: str = "", # Entrer votre utilisateur
        password: str = "", # Entre le mot de passe d'utilisateur
        dsn: str = "localhost:1521/freepdb1",
    ):
        self.user = os.getenv("ORACLE_USER", user)
        self.password = os.getenv("ORACLE_PASSWORD", password)
        self.dsn = os.getenv("ORACLE_DSN", dsn)
        self.conn = None

    def connect(self):
        """Ouvre une connexion Oracle si elle n'est pas deja active."""
        if self.conn is None:
            self.conn = oracledb.connect(
                user=self.user,
                password=self.password,
                dsn=self.dsn,
            )
        return self.conn

    def cursor(self):
        """Retourne un nouveau curseur sur la connexion active."""
        conn = self.connect()
        return conn.cursor()

    def commit(self):
        """Valide la transaction en cours."""
        if self.conn is not None:
            self.conn.commit()

    def rollback(self):
        """Annule la transaction en cours."""
        if self.conn is not None:
            self.conn.rollback()

    def close(self):
        """Ferme proprement la connexion Oracle."""
        if self.conn is not None:
            try:
                self.conn.close()
            finally:
                self.conn = None
