# baza danych - silnik bazy danych
# sql
# mysql, postgres, MSSql, Oracle, terradata

import sqlite3

try:
    sql_connection = sqlite3.connect('sqlite_db.db')
    cursor = sql_connection.cursor()
    print("Baza danych jest podłaczona")
except sqlite3.Error as e:
    print("Błąd:", e)
finally:
    if sql_connection:
        sql_connection.close()
# Baza danych jest podłaczona
# sql manager studio, oracle Gui, phpmyadmin, pgAdmin, dBeaver, TablePlus
