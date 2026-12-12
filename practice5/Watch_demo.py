
import sqlite3

# Создаём учебную базу данных в памяти
connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

# Создаём таблицу пользователей
cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT
)
""")

# Добавляем две вымышленные записи
cursor.executemany(
    "INSERT INTO users (name) VALUES (?)",
    [("Mitzuki",), ("Вайбкодер",)]
)

# Безопасный поиск пользователя
def search_user(username):
    cursor.execute(
        "SELECT name FROM users WHERE name = ?",
        (username,)
    )
    return cursor.fetchall()

print("Учебная база SQLite")
print("В базе есть пользователи: Mitzuki и Вайбкодер .")

username = input("Введите имя для поиска: ")

result = search_user(username)

if result:
    print("Найдено:", result)
else:
    print("Пользователь не найден.")

connection.close()