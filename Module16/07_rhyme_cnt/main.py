people = int(input("Количество человек: "))
list_people = []
for i_nm in list(range(people)):
    list_people.append(i_nm + 1)


counting = int(input("Какое число в считалке? "))
print("Значит, выбывает каждый", counting, "- й человек")
count_start = list_people[0]

count_delete = 1
start = False
a = 0
while len(list_people) != 1:
    for index in list_people:
        if count_start == index:
            start = True
        if count_delete == counting:
            print("\nТекущий круг людей: ", list_people)
            print("Начало счета с номера ", count_start)
            print('Выбывает игрок под номером :', index)
            if list_people.index(index) != len(list_people)-1:
                count_start = list_people[list_people.index(index) + 1]
            else:
                count_start = list_people[0]
            list_people.remove(index)
            count_delete = 1
            start = False
        if start:
            count_delete += 1


print('Остался игрок под номером :', str(list_people[0]))
