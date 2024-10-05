from typing import Generator


# Способ реализации: класс-итератор
class MyIterator:
    """
    Пользовательский итератор, генерирующий квадраты чисел до заданного предела.

    number (int): Предел, до которого генерируются квадраты.

    Attributes:
        number (int): Предел, до которого генерируются квадраты.
        i_number (int): Текущий номер итерации.

    Methods:
        __iter__(): Возвращает сам объект итератора.
        __next__(): Возвращает следующее в итерации значение числа в квадрате.

    """

    def __init__(self, number: int) -> None:
        """ Инициализирует объект MyIterator с указанным пределом. """
        self.number = number
        self.i_number = 0

    def __iter__(self):
        """ Возвращает сам объект итератора. """
        return self

    def __next__(self) -> int:
        """
        Создает следующее значение числа в квадрате.

        :return (int): Квадрат текущего числа в итерации.

        Raises:
            StopIteration: Если текущее число превышает указанный предел.
        """
        self.i_number += 1
        if self.i_number < self.number:
            return self.i_number ** 2
        else:
            raise StopIteration


my_iterator = MyIterator(10)
print('Способ реализации: класс-итератор.')
for number_squares in my_iterator:
    print(f'{my_iterator.i_number} ** 2 = {number_squares}')


# Способ реализации: функция-генератор
def my_generator_func(number: int = 10) -> Generator[int, None, None]:
    """
    Генерирует квадраты чисел до заданного предела с помощью генератора.

    number (int): Предел, до которого генерируются квадраты. По умолчанию равен 10.

    Yields:
        int: Квадрат каждого числа в итерации.

    """
    for i_number in range(1, number):
        yield i_number ** 2


my_generator = my_generator_func()
print('\nСпособ реализации: функция-генератор.')
for number_squares in my_generator:
    print(number_squares, end=' ')

# Способ реализации: генераторное выражение
generator = (number ** 2 for number in range(1, 10))
print('\n\nСпособ реализации: генераторное выражение.')
for number_squares in generator:
    print(number_squares, end=' ')
