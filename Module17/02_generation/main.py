number = int(input("Введите длину списка: "))
list1 = list(range(number))
print("Ваш список: ", list1)
list2 = [1 if num % 2 == 0 else num % 5 for num in list1]
print("Результат: ", list2)
