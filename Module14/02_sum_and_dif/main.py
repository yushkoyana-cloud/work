# TODO здесь писать код
# ## Задача 2
# . Сумма и разность
# ### Что нужно сделать
# Напишите две функции. Первая принимает одно целое положительное число N и находит сумму всех цифр в числе. Вторая принимает число N и считает количество цифр в числе. В ответ выводится разность суммы чисел и количества.
#
# **Пример работы программы:**
#
# ```bash
# Введите число: 500
#
# Сумма чисел: 5
# Количество цифр в числе: 3
# Разность суммы и количества цифр: 2


def numbers(number):
    summ = 0
    for num in str(number):
        summ += int(num)
    return summ


def count_numbers(number):
    count = 0
    while number > 0:
        count += 1
        number //= 10
    return count


request = int(input("Введите число: "))
sending = numbers(request)
sending_count = count_numbers(request)

print("\nСумма чисел:", sending)
print("Количество цифр в числе:", sending_count)
print("Разность суммы и количества цифр:", sending - sending_count)
