import random

list_1 = [round(random.uniform(5, 10), 2) for index_1 in range(50)]
print("Первая команда", list_1)
list_2 = [round(random.uniform(5, 10), 2) for index_2 in range(20)]
print("Вторая команда", list_2)
list_3 = []
for index_3 in range(len(list_1)):
    if index_3 <= (len(list_2) - 1):
        a = list_1[index_3]
        b = list_2[index_3]
        if a > b:
            list_3.append(a)
        else:
            list_3.append(b)
    else:
        break

print("Победители тура: ", list_3)
