import os

path = os.path.abspath(os.path.join("..", "..", "Module23", "04_chat"))
# path = input("Укажите полный путь к папке где будет храниться чат: ")
full_path = os.path.join(path, "chat.txt")
name_user = input("Enter your nick_name: ")
while True:
    try:
        with (open(full_path, "r", encoding="utf-8") as read_file,
              open(full_path, "a", encoding="utf-8") as write_file):
            value_input = int(input(
                "Выберите одно из действий: \n 1. Посмотреть текущий текст чата. \n "
                "2. Отправить сообщение \n "
                "3. Выйти \n"))

            if value_input == 3:
                break
            elif value_input == 1:
                r_file = read_file.read()
                print(r_file)
            elif value_input == 2:
                message = input("Введите ваше сообщение: ")
                write_file.write(f"{name_user}: {message}\n")

    except FileNotFoundError:
        with open(full_path, "w", encoding="utf-8") as write_file:
            write_file.write("")

