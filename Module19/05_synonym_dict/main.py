text = int(input("Введите количество пар слов: "))
new_dict = dict()
for _ in range(text):
    word = input("Введите пару слов через тире без пробелов: ")
    word_list = word.split("-")
    if len(word_list) == 2:
        new_dict[word_list[0]] = word_list[1]
        new_dict[word_list[1]] = word_list[0]
        new_dict[word_list[0]] = word_list[1].lower()
        new_dict[word_list[1]] = word_list[0].lower()

while True:
    new_text = input("Введите слово для поиска: ").lower()
    if new_dict.get(new_text):
        print(f"Синоним: {new_dict.get(new_text)}")
        break
    else:
        print("Такого слова в словаре нет.")
