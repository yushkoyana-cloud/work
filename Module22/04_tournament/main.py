file = open("first_tour.txt", 'r', encoding='utf-8')

max_ball = 0
array_ball = []
array_fio = dict()
for i_line in file:
    info = i_line.split()
    if len(info) > 1:
        if int(info[2]) > int(max_ball):
            array_ball.append(int(info[2]))
            array_fio[int(info[2])] = [f"{info[0][0]}.", info[1]]
    else:
        max_ball = info[0]
file.close()
array_ball.sort(reverse=True)

file = open("second_tour.txt", 'w', encoding='utf')
file.write(f"{str(len(array_ball))}")

for index, i_line in enumerate(array_ball):
    file.write(f"\n{index + 1}) {array_fio[i_line][0]}{array_fio[i_line][1]} - {i_line} баллов")
file.close()
