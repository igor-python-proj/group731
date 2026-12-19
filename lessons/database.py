# SQL - язык запросов к базам данных; SQLite - лёгкая СУБД, которая хранит всю базу в одном файле.
# sqlite3 - встроенный в Python модуль для работы с SQLite, устанавливать ничего не нужно.
import sqlite3
from os import times_result


# name = input("введите ваше имя: ")
# print(name)
def create_tables(connection):
    # CREATE TABLE - SQL-запрос на создание таблицы; Python не проверяет SQL заранее, ошибка в запросе всплывёт только при выполнении.
    # IF NOT EXISTS спасает при повторном запуске: если таблица уже есть, запрос просто ничего не делает.
    connection.execute("""
       CREATE TABLE IF NOT EXISTS students (
           id INTEGER PRIMARY KEY,
           name TEXT,
           age INTEGER,
           city TEXT
       )
    """)


# CRUD - Create=INSERT, Read=SELECT, Update, Delete
def add_student(connection, name, age, city):
    print(f"внутри add student {name, age, city}")
    # INSERT добавляет строки в таблицу; id не указывают - SQLite сам назначит его, потому что id объявлен как INTEGER PRIMARY KEY.
    connection.execute("""
        INSERT INTO students (name, age, city) VALUES
        (?, ?, ?)
        """, (name, age, city)
    )

    # commit() сохраняет изменения в файле базы данных: без него вставленные строки не запишутся на диск.
    # connection.commit()


def get_all_students(connection):
    # connection.execute() выполняет SQL-запрос, а fetchall() забирает все строки результата.
    # to_return = connection.execute(
    #     "SELECT * FROM students"  # * означает "все колонки"
    # ).fetchall()  # список кортежей: одна строка таблицы - один кортеж
    to_return = connection.execute("""
        SELECT name, id FROM students
    """).fetchall()
    return to_return

def get_student(connection, student_id):
    # WHERE отбирает строки по условию; id - первичный ключ, поэтому подходящая строка максимум одна.
    # fetchone() вернёт кортеж или None, если строки с таким id нет (например, id 2222 в примере ниже).
    # Знаки "?" - места для значений из кортежа: sqlite3 передаёт их отдельно от текста SQL и сам экранирует,
    # поэтому подстановка через "?" безопаснее склейки f-string и защищает от SQL-инъекции.
    to_return = connection.execute("""
    SELECT * FROM students WHERE id = ?
    """, (student_id,)  # (student_id,) - кортеж из одного элемента, запятая обязательна
    ).fetchone()
    return to_return

def get_student_by_name(connection, name):
    # Одно имя может встречаться у нескольких студентов, поэтому fetchall() возвращает список кортежей.
    # Если совпадений нет, получится пустой список [].
    to_return = connection.execute("""
        SELECT * FROM students WHERE name = ?
        """, (name,)
    ).fetchall()
    return to_return

def delete_student(connection, student_id):
    # WHERE обязателен: без него DELETE удалит все строки таблицы.
    # Если строки с таким id нет, ошибки не будет: запрос просто удалит 0 строк.
    connection.execute("""
        DELETE FROM students WHERE id = ?
    """, (student_id,)
    )
    # commit() сохраняет на диск и это удаление, и все предыдущие незакоммиченные изменения этого соединения
    # (например, INSERT из add_student, где commit() закомментирован).
    connection.commit()


def update_student(
        connection,
        student_id,
        name,
        age,
        city,
):
    # UPDATE перезаписывает указанные колонки у всех строк, подходящих под WHERE; без WHERE изменились бы все строки.
    # Порядок "?" соответствует порядку в SET: name, age, city, а последний "?" - это id из WHERE.
    # Если id не найден, ошибки не будет: изменится 0 строк.
    connection.execute("""
    UPDATE students 
    SET name = ?, age = ?, city = ?
    WHERE id = ?
    """, (name, age, city, student_id))
    connection.commit()

if __name__ == '__main__':
    # connect() открывает соединение (connection) с базой данных;
    # если файла "database.db" ещё нет, SQLite создаст его - данные живут в файле и сохраняются между запусками.
    conn = sqlite3.connect("database.db")  # путь относительный: файл создаётся в текущей рабочей папке, а не рядом со скриптом
    # для начала нужно создать таблицу
    create_tables(conn)

    # добавим данные
    add_student(conn, name="Igor", age=35, city="Bishkek")
    add_student(conn, name="Almaz", age=25, city="Karakol")
    add_student(conn, name="Zalkar", age=25, city="Karakol")
    add_student(conn, name="Damir", age=45, city="Kara-Balta")
    add_student(conn, name="Ali", age=20, city="Bishkek")


    # получение данных
    result = get_all_students(conn)
    print(result)  # пустой список [] - если в таблице ещё нет строк
    for row in result:
        print(row)  # кортеж можно распаковать: id, name, age, city = row

    my_student = get_student(conn, 2222)  # id 2222 нет в таблице: fetchone() вернёт None
    print(my_student)

    my_students = get_student_by_name(
        conn,
        name="Igor"
    )
    print(my_students)

    # удалить данные
    print("=== удаление ===")
    delete_student(conn, 1111)  # id 1111 нет: DELETE не упадёт, просто удалит 0 строк
    result = get_all_students(conn)
    print(result)

    update_student(conn, student_id=2, name="Iskender", age=25, city="Karakol")
    my_student = get_student(conn, 2)
    print(my_student)

    # close() закрывает соединение и освобождает файл базы; после этого запросы через conn уже не выполнить.
    conn.close()
