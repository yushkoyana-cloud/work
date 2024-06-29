# TODO здесь писать код
while True:
    original_list = []
    amount = int(input('Введите кол-во символов в списке: '))
    for _ in range(amount):
        value = int(input('Введите число: '))
        original_list.append(value)
    print(original_list)
    shift = int(input('Введите необходимый сдвиг: '))
    while shift > len(original_list):
        print("Вы ввели размер сдвига больше чем длина списка, попробуйте еще раз")
        shift = int(input('Введите необходимый сдвиг: '))

    new_list = []
    for number in range(len(original_list)):
        new_list.append(original_list[number - shift])
    print(new_list)
