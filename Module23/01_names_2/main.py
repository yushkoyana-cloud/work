summ = 0
count = 0
try:
    people_file = open("people.txt", "r", encoding="utf-8")
    for i_line in people_file:
        length = len(i_line)
        count += 1
        if i_line.endswith("\n") or i_line.endswith(" "):
            length -= 1
        summ += length
        if length < 3:
            print("Ошибка: Длина {} строки меньше трех символов".format(count))
    people_file.close()

except FileNotFoundError:
    print("Файл не найден!")
finally:
    print("Найденная сумма символов: ", summ)


