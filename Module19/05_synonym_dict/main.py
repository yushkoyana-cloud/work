text = int(input("Введите количество пар слов: "))
new_dict = dict()

numerals = {
    1: "Первая",
    2: "Вторая",
    3: "Третья",
    4: "Четвёртая",
    5: "Пятая",
    6: "Шестая",
    7: "Седьмая",
    8: "Восьмая",
    9: "Девятая",
    10: "Десятая"
}
for i in range(text):
    word = input(f"{numerals[i + 1]} пара: ")
    word_list = word.split("-")
    if len(word_list) == 2:
        new_dict[word_list[0].lower()] = word_list[1]
        new_dict[word_list[1].lower()] = word_list[0]

while True:
    new_text = input("Введите слово для поиска: ").lower()
    if new_dict.get(new_text):
        print(f"Синоним: {new_dict.get(new_text)}")
        break
    else:
        print("Такого слова в словаре нет.")
