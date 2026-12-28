from pathlib import Path
import sqlite3

class db:
    def __init__(self, db_name="owlnet.db", schema_name="schema.sql"):
        self.db_path = Path.cwd() / db_name
        self.schema_path = Path.cwd() / schema_name
        self.conn = sqlite3.connect(self.db_path)
        self.cur = self.conn.cursor()
        print(self.schema_path)

    def init_db(self):
        self.conn.executescript(self.schema_path.read_text(encoding="utf-8"))
        self.conn.commit()

    def create_user(self, username: str, password: str):
        return