word = input("Введите слово: ")
word1 = [simbol for simbol in word]
print(word1)
index_1 = word1.index("h")
print(index_1)
index_2 = word.rindex("h")
print(index_2)
word2 = word1[index_1 + 1 : index_2 ]
print(''.join(word2[::-1]))  # NOTE таким образом получится собрать из списка символов единую строку
