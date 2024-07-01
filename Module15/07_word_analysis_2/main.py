original_list = []
amount = int(input("Введите кол-во слов в списке: "))
for _ in range(amount):
    value = input("Введите слово: ")
    original_list.append(value)
print("Список введенных слов: ", original_list)

palindrome_list = []

for index in original_list:
    word = ""
    for i in index:
        word = i + word
    if index == word:
        palindrome_list.append(index)
print("Слова являются палиндромом:", palindrome_list)
