def open_list(obj, new_list):
    if isinstance(obj, (int, float, bool, str)):
        new_list.append(obj)
    elif isinstance(obj, list):
        for item in obj:
            open_list(item, new_list)


nice_list = [1, 2, [3, 4], [[5, 6, 7], [8, 9, 10]],
             [[11, 12, 13], [14, 15], [16, 17, 18]]]

new_list = []
open_list(nice_list, new_list)
print(f"nice_list = {nice_list} \nОтвет: {new_list}")
