text = input("Введите строку, содержащую пробелы: ")
words = text.split()
longest_word = max(words, key=len)
print("Самое длинное слово:", longest_word)
# TODO не отображён параметр "Длина этого слова"
