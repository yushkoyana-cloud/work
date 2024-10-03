import os
from collections.abc import Iterable


def error_log_generator(path: str, text: str) -> Iterable:
    """Функция error_log_generator получат путь к файлу, обрабатывает его и отправляет строку с ошибкой."""
    with open(path, 'r', encoding='utf8') as file_out:
        for line in file_out:
            if text in line:
                yield line


def main():
    input_file_path = os.path.join('data', 'work_logs.txt')
    output_file_path = os.path.join('data', 'output.txt')

    error_message = 'ERROR'
    try:
        """Проверяем обрабатываем файл на наличие, лог-файл не проверяем, т.к. он создаться при записи."""
        if os.path.exists(input_file_path):
            with open(output_file_path, 'w', encoding='utf8') as output:
                for error_line in error_log_generator(input_file_path, error_message):
                    output.write(error_line)
            print("\nФайл успешно обработан.")
        else:
            raise FileNotFoundError('\nВ указанной директории файл отсутствует.')
    except FileNotFoundError as exc:
        print(exc)


main()
