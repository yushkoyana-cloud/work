count_order = int(input("Введите количество заказов: "))
order_dict = dict()

numerals = {
    1: "Первый",
    2: "Второй",
    3: "Третий",
    4: "Четвёртый",
    5: "Пятый",
    6: "Шестой",
    7: "Седьмой",
    8: "Восьмой",
    9: "Девятый",
    10: "Десятый"
}


for i in range(count_order):
    order = input(f"{numerals[i + 1]} заказ: ")
    order_list = order.split()
    if len(order_list) == 3:
        if not order_dict.get(order_list[0]):
            order_dict[order_list[0]] = dict()

        if order_dict[order_list[0]].get(order_list[1]):
            order_dict[order_list[0]][order_list[1]] += int(order_list[2])
        else:
            order_dict[order_list[0]][order_list[1]] = int(order_list[2])
    else:
        print("Заказ должен содержать через пробел: Фамилия, Наименование пиццы, количество!")

for i in order_dict:
    print(f"{i}:")
    for j in sorted(order_dict[i].keys()):
        print(" " * 3, "{1}:{2}".format(i, j, order_dict[i][j]))
