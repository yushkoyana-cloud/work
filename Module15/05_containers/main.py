# TODO здесь писать код
container = int(input("Введите количество контейнеров: "))
weights = []
count = 0
for index in range(container):
    count += 1
    print(count, "контейнер,", end="")
    weight = int(input(" введите вес в порядке убывания не более 200 кг.: "))
    if weight > 200:
        print("Вес контейнера не может быть больше 200 кг.")

    else:
        weights.append(weight)
print("Все контейнеры", weights)
new_container = int(input("Введите вес нового контейнера: "))
if new_container > 200:
    print("Вес нового контейнера не может быть больше 200 кг.")
count_2 = 1
for i in weights:
    if new_container > i:
        break
    count_2 += 1
print("Номер, который получит новый контейнер:", count_2)