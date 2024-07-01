name = ['Артемий', 'Борис', 'Влад', 'Гоша', 'Дима', 'Евгений', 'Женя', 'Захар']
new_list = []
count = 0
for index in name:
    if count % 2 == 0:
        new_list.append(index)
    count += 1
print(*new_list)  # так тоже можно
