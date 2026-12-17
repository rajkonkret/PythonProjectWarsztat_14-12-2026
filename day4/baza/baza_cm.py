# context manager
# with
# ułatwia i pozwala bna bezpecieczniejszzą prace z plikami, baza danych
import sqlite3

from types import TracebackType


# __enter__, __exit__
class SqliteCM:
    def __init__(self, db_name):
        self.db_name = db_name
        self.conn = None

    def __enter__(self):
        self.conn = sqlite3.connect(self.db_name)
        return self.conn

    # wykona sie zawsze
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ):
        if self.conn:
            self.conn.commit()
            self.conn.close()


db_name = "sqlite_cm.db"
with SqliteCM(db_name) as conn:
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT);")
    cursor.execute("INSERT INTO users (name) VALUES (?);", ("John",))