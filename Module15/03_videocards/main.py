quantity = int(input("Введите количество видеокарт: "))
old_list = []
new_list = []
for _ in range(quantity):
    video_card = int(input("Введите видеокарту: "))
    old_list.append(video_card)
print("Старый список видеокарт: ", old_list)

a = max(old_list)
for index in old_list:
    if index != a:
        new_list.append(index)
print("Новый список видеокарт: ", new_list)
