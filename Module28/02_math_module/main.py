class MyMath:

    @classmethod
    def circle_len(cls, radius: int) -> float:
        '''Функция вычисляет длину окружности через диаметр'''
        result = (2 * 3.14 * radius)
        return result

    @classmethod
    def circle_sq(cls, radius: int) -> float:
        '''Функция вычисляет площадь круга через радиус'''
        result = (3.14 * (radius ** 2))
        return result

    @classmethod
    def cubevolume(cls, edge: int) -> float:
        '''Функция вычисляет объем куба'''
        result = (edge ** 3)
        return result

    @classmethod
    def splherearea(cls, radius: int) -> float:
        '''Функция вычисляет площадь поверхности сферы'''
        result = (4 * 3.14 * (radius ** 2))
        return result


res_1 = MyMath.circle_len(5)
res_2 = MyMath.circle_sq(6)
print(res_1)
print(res_2)


