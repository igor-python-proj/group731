# SQL - язык запросов к базам данных; SQLite - лёгкая СУБД, которая хранит всю базу в одном файле.
# sqlite3 - встроенный в Python модуль для работы с SQLite, устанавливать ничего не нужно.
import sqlite3

# name = input("введите ваше имя: ")
# print(name)


if __name__ == '__main__':
    # connect() открывает соединение (connection) с базой данных;
    # если файла "database.db" ещё нет, SQLite создаст его - данные живут в файле и сохраняются между запусками.
    conn = sqlite3.connect("database.db")  # путь относительный: файл создаётся в текущей рабочей папке, а не рядом со скриптом
    # для начала нужно создать таблицу
    # CREATE TABLE - SQL-запрос на создание таблицы; Python не проверяет SQL заранее, ошибка в запросе всплывёт только при выполнении.
    # IF NOT EXISTS спасает при повторном запуске: если таблица уже есть, запрос просто ничего не делает.
    conn.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        city TEXT
    )
    """)

    # добавим данные
    # INSERT добавляет строки в таблицу; id не указывают - SQLite сам назначит его, потому что id объявлен как INTEGER PRIMARY KEY.
    conn.execute("""
    INSERT INTO students (name, age, city) VALUES
    ('Igor', 35, 'Bishkek')
    """)
    conn.execute("""
    INSERT INTO students (name, age, city) VALUES
    ('Almaz', 25, 'Karakol')
    """)
    # commit() сохраняет изменения в файле базы данных: без него вставленные строки не запишутся на диск.
    # conn.commit()

    # получение данных
    # conn.execute() выполняет SQL-запрос, а fetchall() забирает все строки результата.
    result = conn.execute(
        "SELECT * FROM students"  # * означает "все колонки"
    ).fetchall()  # список кортежей: одна строка таблицы - один кортеж
    print(result)  # пустой список [] - если в таблице ещё нет строк
    for row in result:
        print(row)  # кортеж можно распаковать: id, name, age, city = row


    # close() закрывает соединение и освобождает файл базы; после этого запросы через conn уже не выполнить.
    conn.close()
