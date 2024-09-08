from random import choice
class Water:
    def __add__(self, other):
        if isinstance(other, Air):
            return Storm()
        elif isinstance(other, Fire):
            return Steam()
        elif isinstance(other, Earth):
            return Dirt()
        else:
            return None

class Air:
    def __add__(self, other):
        if isinstance(other, Water):
            return Storm()
        elif isinstance(other, Fire):
            return Lightning()
        elif isinstance(other, Earth):
            return Dust()
        elif isinstance(other, Air):
            return Hurricane()
        else:
            return None



class Fire:
    def __add__(self, other):
        if isinstance(other, Water):
            return Steam()
        elif isinstance(other, Air):
            return Lightning()
        elif isinstance(other, Earth):
            return Lava()
        else:
            return None

class Earth:
    def __add__(self, other):
        if isinstance(other, Water):
            return Dirt()
        elif isinstance(other, Air):
            return Dust()
        elif isinstance(other, Fire):
            return Lava()
        else:
            return None


class Storm:
    result = "Вода + Воздух = Шторм"


class Steam:
    result = "Вода + Огонь = Пар"


class Dirt:
    result = "Вода + Земля = Грязь"


class Lightning:
    result = "Воздух + Огонь = Молния"


class Dust:
    result = "Воздух + Земля = Пыль"


class Lava:
    result = "Огонь + Земля = Лава"

class Hurricane:
    result = "Воздух + Воздух = Ураган"


elem = [Water(), Air(), Fire(), Earth()]
number_magic_elem = int(input('Сколько создать магических элементов? '))
for num in range(number_magic_elem):
    try:
        fst_elem = choice(elem)
        scd_elem = choice(elem)
        magic_elem = fst_elem + scd_elem
        if magic_elem is None:
            raise ValueError('Нет такого магического элемента')
        else:
            print(magic_elem.result)
    except ValueError as exc:
        print(exc)
