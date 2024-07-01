# TODO здесь писать код
numbers_list = [7, 14, 3, 18, 21, 10, 9, 6]
new_numbers_list = []
count = 0
for index in numbers_list:
    if index % 2 == 0:
        new_numbers_list.append(index)
print("Четные числа", new_numbers_list)

for index_1 in range(len(new_numbers_list) - 1, -1, -1):
    print(new_numbers_list[index_1], end=" ")
