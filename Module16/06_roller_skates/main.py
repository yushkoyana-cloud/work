number_of_skates = int(input("Введите кол-во коньков: "))
number_of_people = int(input("Введите кол-во людей: "))
count = 0
list1 = []
list2 = []
for _ in range(number_of_skates):
    count += 1
    print("Размер", count, "- й пары:", end=" ")
    size = int(input())
    list1.append(size)
print("Список размеров коньков:", list1)
count_2 = 0
for _ in range(number_of_people):
    count_2 += 1
    print("Размер ноги", count_2, "- го", "человека: ", end=" ")
    size_2 = int(input())
    list2.append(size_2)
print("Список размеров ног людей:", list2)

list3 = []
count_3 = 0
for i in list1:
    if i in list2:
        count_3 += 1
        list3.append(i)
print("Наибольшее кол-во людей, которые могут взять ролики: ", count_3, list3)
