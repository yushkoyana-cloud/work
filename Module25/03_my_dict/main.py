class Dictionary:
    """
    Dictionary - Родительский класс, который имитирует создание словаря
    Args:
        key (str): Ключ словаря
        value (int): Значение словаря
    """

    def __init__(self, key="key", value=0):
        self.key = key
        self.value = value


class MyDict(Dictionary):
    """
    MyDict - под класс, который имитирует получение данных из словаря
    Установку данных в словарь
    """

    def __init__(self):
        super().__init__()

    def get(self, key):
        """ Геттер для получения ключа

        :return: value
        :rtype: int

        """

        return self.value if key == self.key else 0

    def set(self, key, value):
        """ Сеттер для установки ключа и значения
        Args:
            key (str): Ключ словаря
            value (int): Значение словаря
        """
        self.key = key
        self.value = value


my_dict = MyDict()

print(my_dict.get('key5'))  # 0
my_dict.set(key='key5', value=5)
print(my_dict.get('key5'))  # 0
