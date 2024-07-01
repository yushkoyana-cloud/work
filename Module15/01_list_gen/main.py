number = int(input("Введите целое число: "))
list_new = []
for index in range(number + 1):
    if index % 2 != 0:
        list_new.append(index)
print(list_new)
