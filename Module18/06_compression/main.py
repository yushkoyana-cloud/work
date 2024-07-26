line = input('Введите строку: ')

count_list = []
count = 1
for i in range(len(line)):
    if line[i] == line[i + 1:i + 2]:
        count += 1
        continue
    count_list.append(''.join([line[i], str(count)]))
    count = 1
print('\nЗакодированная строка:', ''.join(count_list))
