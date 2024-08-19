file = open("numbers.txt", 'r', encoding='utf-8')

summa = 0
for i_line in file:
    info = i_line.split()
    for j_line in info:
        summa += int(j_line)
file.close()
file_answer = open("answer.txt", "w")
file_answer.write(str(summa))
file_answer.close()
