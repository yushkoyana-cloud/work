some_text = input("Введите строку: ")
some_dict = dict()
for i in some_text:
    if some_dict.get(i):
        some_dict[i] += 1
    else:
        some_dict[i] = 1
count = 0
for j in some_dict.values():
    if j % 2 != 0:
        count += 1

if count <= 1:
    print("Можно сделать палиндромом")
else:
    print("Нельзя сделать палиндромом")
