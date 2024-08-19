import os


def print_dirs(project, count):
    for j in os.listdir(project):
        full_name = os.path.join(project, j)
        if os.path.isdir(full_name):
            print_dirs(full_name, count)
            count[0] += 1
        elif os.path.isfile(full_name):
            count[1] += 1
            count[2] += os.path.getsize(full_name)


array_path = [0, 0, 0]
project_list = ["Module14"]
for i in project_list:
    path = os.path.abspath(os.path.join("..", "..", i))
    print_dirs(path, array_path)
    print("Количество подкаталогов: ", array_path[0])
    print("Количество файлов: ", array_path[1])
    print("Размер файлов: ", array_path[2] / 1024)
