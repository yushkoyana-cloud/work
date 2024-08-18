file = open("zen.txt", "r")
file_list = []
for line in file:
    file_list.append(line)
file_list.reverse()
file_list_1 = "".join(file_list)
print(file_list_1)
file.close()
