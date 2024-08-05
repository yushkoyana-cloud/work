def sorted_tuple(my_tuple_new):
    my_list = list(my_tuple_new)
    sorted_tuple = True
    for j in my_list:
        if not isinstance(j, int):
            sorted_tuple = False
            break

    if sorted_tuple:
        my_list.sort()
        my_tuple_new = tuple(my_list)

    return my_tuple_new


my_tuple = (6, 3, -1, 8, 4, 10, -5)
print(sorted_tuple(my_tuple))

my_tuple = (6, 3, -1, 8, 4, 10, -5.5)  # проверяем, что сортировка не происходит
print(sorted_tuple(my_tuple))
