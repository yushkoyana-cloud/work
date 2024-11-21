import time

class LoggerDecorator:
    '''Класс-декоратор логирующий аргуметы
    и время выполнения функций.'''

    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        start = time.time()
        result = self.func(*args, **kwargs)
        end = time.time() - start
        print(f'Вызывается функция {self.func.__name__}')
        print(f'Аргументы {args, kwargs}')
        print(f'Результат: {result}')
        print(f'Время выполнения: {end} секунд.')
        return self.func(*args, **kwargs)


@LoggerDecorator
def complex_algorithm(arg1, arg2):
    # Здесь выполняется сложный алгоритм
    result = 0
    for i in range(arg1):
        for j in range(arg2):
            with open('test.txt', 'w', encoding='utf8') as file:
                file.write(str(i + j))
                result += i + j
    return result


# Пример вызова функции с применением декоратора
result = complex_algorithm(10, 50)
