# TODO здесь писать код
import random
value_list = []
count_2 = 0

while count_2 < 15 :
    value_list.append(random.randint(1, 15) )
    count_2 += 1
print("До сортировки: ", value_list)

count = 0
count_list = len(value_list)
while count < count_list:
    count_1 = count + 1
    while count_1 < count_list:
        if value_list[count] > value_list[count_1]:
            value_list[count], value_list[count_1] = value_list[count_1], value_list[count]
        count_1 += 1
    count += 1

print("После сортировки", value_list)










