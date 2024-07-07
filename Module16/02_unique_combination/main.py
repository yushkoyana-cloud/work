def merge_sorted_lists(list1):
    for index_1 in range(len(list1)):
        for index_2 in range(index_1 + 1, len(list1)):
            if list1[index_2] < list1[index_1]:
                list1[index_2], list1[index_1] = list1[index_1], list1[index_2]


# TODO функция merge_sorted_lists должна принимать два аргумента - оба списка
#  И чтобы убрать дубликаты достаточно всего одного цикла,
#  в котором проверить, если числа нет в первом списке, то добавить его туда. Например, так:
# list1.append(num)
# TODO и перед выводом результата в консоль финальный список можно отсортировать по возрастанию значений элементов

list1 = [4, 5, 9, 1, 7, 3, 6]
list2 = [2, 4, 5, 6, 8, 10, 8]
list1.extend(list2)
print("Список после первого объединения:", list1)
merged = merge_sorted_lists(list1)
print("Сортировка", list1)
for i in list1:
    index_List = list1.index(i) + 1
    if len(list1) > index_List and list1[index_List] == i:
        list1.remove(i)

print("Список после удаления повторяющихся элементов:", list1)
