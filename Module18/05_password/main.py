count = 0
while True:
    text = input("\nПридумайте пароль \n(пароль должен состоять минимум из восьми символов,"
                 " \nв нём должны быть хотя бы одна большая буква и хотя бы три цифры): ")
    count = 0
    count_2 = 0
    for i in text:
        if i.isdigit():
            count += 1
        if i.isupper():
            count_2 += 1
    if count < 3 or not count_2 or len(text) < 8:
        print("Пароль ненадёжный. Попробуйте ещё раз.")
    else:
        print("Это надёжный пароль!")
        break
