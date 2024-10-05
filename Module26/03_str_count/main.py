import os
from _collections_abc import Iterator


def strings_count(directory: str) -> Iterator:
    for root, dirs, files in os.walk(directory):
        for file in files:
            count = 0
            if os.path.join(root, file).endswith('.py'):
                curr_file = open(os.path.join(root, file), 'r', encoding='utf-8')
                for line in curr_file.readlines():
                    if not (line == '\n' or line.strip().startswith(('"', '#', "'"))
                            or line.strip().startswith(('"""', "'''"))):

                        # обрабатываем комментарии вида """ и ''''"):
                        # NOTE для обработки многострочных комментариев нужно дополнить данный алгоритм
                        # сейчас всё, что будет находиться на строках между ''' или """ не будет учтено как комментарий
                        count += 1
                yield os.path.join(root, file), count


for element in strings_count(directory='C:\\Users\\Yana Yushko\\PycharmProjects\\Python_Basic'):
    print('Файл "{}": строк кода - {}'.format(element[0], element[1]))
