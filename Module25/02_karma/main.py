import random


class KillError(Exception):
    def __init__(self, day, exception):
        message = f'День: {day} Исключение: {exception}'
        super().__init__(message)


class Karma:
    __point = 500

    def get_point():
        return int(Karma.__point)

    def one_day(day, total_carma):

        if random.randint(1, 10) == 1:
            exception = random.choice(['KillError', 'DrunkError', 'CarCrashError',
                                       'GluttonyError', 'DepressionError'])
            with open('karma.log', 'a', encoding='utf-8') as file:
                file.write(f'День: {day} Исключение: {exception}\n')
                try:
                    raise ValueError
                except ValueError:
                    myclass = KillError(day, exception)
                    print(myclass)
                    return total_carma

        else:
            carma = int(random.randint(1, 7))
            total_carma += carma
            print(f'День: {day} Выпало кармы: {carma} Всего кармы: {total_carma}')
            return total_carma


day = 0
total_carma = 0

while total_carma <= Karma.get_point():
    day += 1
    total_carma = Karma.one_day(day, total_carma)
    if total_carma > Karma.get_point():
        print('Вы достигли просветления!')
        break
