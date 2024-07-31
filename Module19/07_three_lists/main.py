def appednd_list(some_dict, array, count):
    for i in array:
        if some_dict.get(i):
            if some_dict.get(i).find(str(count)) == -1:
                some_dict[i] += str(count)
        else:
            if count == 1:
                some_dict[i] = str(count)


array_1 = [1, 2, 3, 4]
array_2 = [2, 4]
array_3 = [2, 3]

some_dict = dict()
appednd_list(some_dict, array_1, 1)
appednd_list(some_dict, array_2, 2)
appednd_list(some_dict, array_3, 3)

elem_all = []
elem_not_all = []
print(some_dict)
for i in some_dict:
    if some_dict[i] == "123":
        elem_all.append(i)
    elif some_dict[i] == "1":
        elem_not_all.append(i)

first_set = set(array_1)
second_set = set(array_2)
third_set = set(array_3)

print("Задача 1:")
print(f"Решение без множеств: {elem_all}")
all_set = first_set & second_set & third_set
print(f"Решение с множеством: {all_set}")

print("Задача 2:")
print(f"Решение без множеств: {elem_not_all}")
all_not_set = first_set - second_set - third_set
print(f"Решение с множеством: {all_not_set}")
