from typing import List
import functools

floats: List[float] = [12.3554, 4.02, 5.777, 2.12, 3.13, 4.44, 11.0001]
print(list(map(lambda x: round(x ** 3, 3), floats)))

names: List[str] = ["Vanes", "Alen", "Jana", "William", "Richards", "Joy"]
print(list(filter(lambda q: len(set(q)) >= 5, names)))

numbers: List[int] = [22, 33, 10, 6894, 11, 2, 1]
print(functools.reduce(lambda a, b: a * b, numbers))
