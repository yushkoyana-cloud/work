import os
from collections.abc import Iterator


def gen_files_path(user_file: str, path=None) -> Iterator:
    if path is None:
        path = os.path.abspath(os.path.sep)
    print(f'Директория поиска: {path}\n')
    for root, dirs, files in os.walk(path):

        print('\nПоиск идет в папках директории')
        for i_dir in dirs:
            yield os.path.join(root, i_dir)
        if user_file in dirs:
            yield (f'\n'
                   f'\n----------------------------------------'
                   f'\nПапка {user_file} находится в директории {root}'
                   f'\n----------------------------------------'
                   f'\n')
        print('\nПоиск идет в файлах директории')
        for i_file in files:
            yield os.path.join(root, i_file)

        if user_file in files:
            yield (f'\n'
                   f'\n----------------------------------------'
                   f'\nФайл {user_file} находится в директории {root}'
                   f'\n----------------------------------------'
                   f'\n')



def main():
    name_file = input("Введите файл, для поиска: ")

    for name in gen_files_path(name_file, "C:\Program Files\Java\jre-1.8"):
        print(name)


main()
