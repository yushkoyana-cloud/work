def number(num, number_stand):
    count = 0
    for i in num:
        if i == number_stand:
            count += 1
            if number_stand == 5:
                num.remove(i)
    return count


# NOTE весь метод number можно было бы заменить подобной конструкцией:
# while 5 in a:
#     a.remove(5)

a = [1, 5, 3]
b = [1, 5, 1, 5]
c = [1, 3, 1, 5, 3, 3]
a.extend(b)
print("Список после первого первого объединения:", a)

count_1 = number(a, 5)
print("Кол-во цифр 5 при первом объединении: ", count_1)
a.extend(c)
count_1 = number(a, 3)
print("Кол-во цифр 3 при первом объединении: ", count_1)
print("Итоговый список:", a)
