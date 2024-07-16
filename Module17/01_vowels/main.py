word = input("Введите слова: ")
list1 = ["а", "е", "и", "о", "у", "ё", "ю", "я", "ы"]
list2 = [letter for letter in word if letter in list1]
print(list2)
