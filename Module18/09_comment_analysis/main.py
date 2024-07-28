def count_uppercase_lowercase(text):
    uppercase = 0
    lowercase = 0
    for i in text:
        if i.isupper():
            uppercase += 1
        elif i.islower():
            lowercase += 1
    return uppercase, lowercase


text = input("Введите строку для анализа: ")
uppercase, lowercase = count_uppercase_lowercase(text)
print("Количество заглавных букв:", uppercase)
print("Количество строчных букв:", lowercase)
