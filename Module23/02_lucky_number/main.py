import random

try:
    gen_int = int(random.randint(1, 13))
    count = 0
    summ = 0
    new_file = open("out_file.txt", 'w')
    while True:
        value_int = int(input("Введите число: "))
        count += 1
        if count == gen_int:
            # TODO случайное исключение получить можно таким способом: random.choice(Exception.__subclasses__())
            raise BaseException("Вас постигла неудача!")
        summ += value_int
        new_file.write(f"{str(value_int)} \n")
        if summ >= 777:
            print("Вы успешно выполнили условие для выхода из порочного цикла!")
            break

except ValueError:
    print("Ошибка! Введите число.")
