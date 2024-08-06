def num_recursion(numerals):
    if numerals == 0:
        return numerals
    else:
        num_recursion(numerals - 1)
        print(numerals)


num = int(input("Введите целое число: "))
num_function = num_recursion(num)
