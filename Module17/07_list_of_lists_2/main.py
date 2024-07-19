nice_list = [[[1, 2, 3], [4, 5, 6], [7, 8, 9]],
             [[10, 11, 12], [13, 14, 15], [16, 17, 18]]]

nice_list_1 = [item for sublist in nice_list for sublist_2 in sublist for item in sublist_2]
print(nice_list_1)
