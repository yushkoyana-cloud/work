import random


class Man:
    def __init__(self, name, degree_satiety, house):
        self.name = name
        self.degree_satiety = degree_satiety
        self.house = house

    def __info__(self):
        return {'Имя': self.name, 'Степень сытости': self.degree_satiety, 'Дом': House.__info__(self.house)}

    def eat(self):  # есть (+ сытость, − еда);
        if self.house.refrigerator < 10:
            Man.buy(self)
        elif self.house.refrigerator == 0:
            Man.work(self)

        self.degree_satiety += 10
        self.house.refrigerator -= 10

    def buy(self):  # ходить в магазин за едой (+ еда, − деньги);
        if self.house.money < 50:
            Man.work(self)

        self.house.money -= 10
        self.house.refrigerator += 20

    def work(self):  # работать (− сытость, + деньги);
        if self.degree_satiety < 20:
            Man.eat(self)

        self.degree_satiety -= 10
        self.house.money += 50

    def play(self):  # играть (− сытость);
        if self.house.money < 50:
            Man.work(self)

        if 0 < self.degree_satiety < 20:
            Man.eat(self)
        elif self.degree_satiety < 0:
            return print("Ты умер")

        self.degree_satiety -= 10


class House:
    def __init__(self, name, refrigerator, money):
        self.name = name
        self.refrigerator = refrigerator
        self.money = money

    def __info__(self):
        return {'Имя': self.name, 'Количество еды': self.refrigerator, 'Количество денег': self.money}


new_house = House("Люкс", 50, 0)
new_man = Man("Петр", 50, new_house)
new_man_2 = Man("Василий", 50, new_house)
array_men = [new_man, new_man_2]
for i in range(1, 366):
    for man in array_men:
        choice = random.randint(1, 6)
        if choice == 1:
            Man.work(man)
        elif choice == 2:
            Man.eat(man)
        else:
            Man.play(man)

        if new_man.degree_satiety < 0:
            print("Умер " + man.name)
            break

        print(f"\nДень: {i}\nКубик: {choice}\n {Man.__info__(man)}")
