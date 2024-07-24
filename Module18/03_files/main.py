file_name = input("Введите имя файла: ")
if file_name.startswith(("@", "№", "$", "%", "^", "&", "*", "(", ")")):
    print("Имя файла содержит недопустимые символы.")
elif file_name.endswith(".txt") or file_name.endswith(".dox"):
    print("Файл назван верно.")
else:
    print("Имя файла должно заканчиваться на .txt или .dox.")
