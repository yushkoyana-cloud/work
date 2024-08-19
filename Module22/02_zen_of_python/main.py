file = open("zen.txt", "r")
file_list = []
for line in file:
    file_list.append(line)
file_list.reverse()
file_list_1 = "".join(file_list)
print(file_list_1)
file.close()
# TODO как сделать так, чтобы между этими двумя строками появился разделитель - перенос строки?
#  Namespaces are one honking great idea -- let's do more of those!If the implementation is easy to explain, it may be a good idea.
#  Сейчас они получились слепленными две в одну строку
