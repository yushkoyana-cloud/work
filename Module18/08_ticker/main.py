first_text = input('Введите строку:')
second_text = input('Введите строку:')

original_list = []
original_list.extend(second_text)

third_text = ''
print_t = ''
count = 0

for i in range(1, len(original_list)):
    count += 1
    new_list = []
    third_text = ''
    for number in range(len(original_list)):
        new_list.append(original_list[number - i])
    third_text = third_text.join(new_list)

    if third_text == first_text:
        print_t = ' '.join(['Первая строка получается из второй со сдвигом', str(i)])
        break

    if count == len(original_list) and print_t == '':
        print_t = ' '.join(['Первую строку нельзя получить из второй с помощью циклического сдвига.'])

print(print_t)
# TODO для второго случая ответ не отобразился:
#  Первая строка: abcd
#  Вторая строка: cdba