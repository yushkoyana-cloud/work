import os
from _collections_abc import Iterator


def gen_files_path(user_file: str, path=None) -> Iterator:
    if path is None:
        path = os.path.abspath(os.path.sep)
    print(f'Директория поиска: {path}\n')
    for root, dirs, files in os.walk(path):

        print('\nПоиск идет в папках директории')
        for i_dir in dirs:
            yield os.path.join(root, i_dir)

        print('\nПоиск идет в файлах директории')
        for i_file in files:
            yield os.path.join(root, i_file)

        if user_file in dirs:
            return print(f'\nПапка {user_file} находится в директории {root}')
        elif user_file in files:
            return print(f'\nФайл {user_file} находится в директории {root}')



def main():
    name_file = input("Введите файл, для поиска: ")
    # "README.txt"


    for name in gen_files_path(name_file, "C:\Program Files\Java\jre-1.8"):
        print(name)


main()