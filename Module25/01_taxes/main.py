# #Задача 1. Налоги
# Что нужно сделать
# Реализуйте иерархию классов, описывающих имущество налогоплательщиков. Она должна состоять из базового класса Property и производных от него классов Apartment, Car и CountryHouse.
#
# Базовый класс должен иметь атрибут worth (стоимость), который передаётся в конструктор, и метод расчёта налога, переопределённый в каждом из производных классов. Налог на квартиру вычисляется как 1/1000 её стоимости, на машину — 1/200, на дачу — 1/500.
#
# Каждый дочерний класс должен иметь конструктор с одним параметром, передающий свой параметр конструктору базового класса.
#
# Разработайте интерфейс программы. Пусть она запрашивает у пользователя количество его денег и стоимость имущества, а затем выдаёт налог на соответствующее имущество и показывает, сколько денег ему не хватает (если это так).

class Property:
    def __init__(self, worth, tax_rate):
        self.worth = worth
        self.tax_rate = tax_rate

    def calculate_tax(self):
        return self.worth * (self.tax_rate)


class Apartment(Property):
    def __init__(self, worth):
        super().__init__(worth, 1 / 1000)


class Car(Property):
    def __init__(self, worth):
        super().__init__(worth, 1 / 200)


class CountryHouse(Property):
    def __init__(self, worth):
        super().__init__(worth, 1 / 500)


def calculate_tax(property_type, worth, user_money):
    if property_type == "Apartment":
        property = Apartment(worth)
    elif property_type == "Car":
        property = Car(worth)
    elif property_type == "CountryHouse":
        property = CountryHouse(worth)
    else:
        return "Неверный ввод"

    tax = property.calculate_tax()
    tax_needed = round(user_money - (worth + tax), 2)
    if tax_needed < 0:
        return f"Налог на {property_type}: {tax}, Итого: {(worth + tax)}, необходимо еще: {tax_needed * (-1)} rub."
    else:
        return f"Налог на {property_type}: {tax}. Итого: {user_money} rub, вам хватает. Остаток: {tax_needed}"


dict_choice = {
    "1": "Apartment",
    "2": "Car",
    "3": "CountryHouse",
    "Apartment": "Apartment",
    "Car": "Car",
    "CountryHouse": "CountryHouse"
}
user_money = int(input("Введите сколько у вас денег: "))
property_type = input("Выберите вид имущества (Apartment - 1, Car - 2, CountryHouse - 3): ")

worth = int(input("Введите стоимость имущества: "))

result = calculate_tax(dict_choice.get(property_type), worth, user_money)
print(result)
