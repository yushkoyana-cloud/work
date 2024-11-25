from collections import Counter


def can_be_poly(word: str) -> bool:
    '''Функция сравнивает остаток от деления длины слова
        с суммой остатка от деления полученных счетчиков букв'''
    return len(word) % 2 == sum(x % 2 for x in Counter(word).values())


print(can_be_poly('abcba'))
print(can_be_poly('abbbc'))
