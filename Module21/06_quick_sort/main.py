def quick_sort(my_list):
    if len(my_list) <= 1:
        return my_list
    sep = my_list[-1]
    left = []
    mid = []
    right = []
    for i in my_list:
        if i < sep:
            left.append(i)
        elif i == sep:
            mid.append(i)
        else:
            right.append(i)
    return quick_sort(left) + mid + quick_sort(right)


my_list = [5, 8, 9, 4, 2, 9, 1, 8]
print(quick_sort(my_list))