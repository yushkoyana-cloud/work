shop = [['каретка', 1200], ['шатун', 1000], ['седло', 300],
        ['педаль', 100], ['седло', 1500], ['рама', 12000],
        ['обод', 2000], ['шатун', 200], ['седло', 2700]]

# TODO здесь писать код

words = ""

while words != "end":
    words = input("Название детали: ")
    count = 0
    summ = 0
    for i_num in range(len(shop)):
        if words == shop[i_num][0]:
            count += 1
            summ += shop[i_num][1]
    print("Кол-во деталей: ", count)
    print("Сумма цен: ", summ)
