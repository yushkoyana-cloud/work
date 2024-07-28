text = input("Введите строку, содержащую пробелы: ")
words = text.split()
longest_word = max(words, key=len)
print("Самое длинное слово: {0} \nДлина этого слова: {1}".format(longest_word, len(longest_word)))
