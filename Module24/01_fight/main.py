from random import randint

#Класс Воин
class Warrior:

    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def info_unit(self):
        print(f"{self.name}\nУровень здоровья {self.health}\nСила удара {self.attack_power}\n")

    def war(self, opponent):
        opponent.health -= self.attack_power
        opponent.print_war()

    def print_war(self):
        print(
            f"Атакует {attacks.name} Защищается {opponent.name} \nУровень здоровья {opponent.name} : {opponent.health}\n")


unit_1 = Warrior("Воин 'Правый'", 100, 20)
unit_2 = Warrior("Воин 'Левый'", 100, 20)
units = [unit_1, unit_2]

while True:
    idx = randint(0, 1)
    attacks, opponent = units[idx], units[idx - 1]
    print(f"Идет битва: {attacks.name} против {opponent.name}!")
    attacks.war(opponent)
    if opponent.health <= 0:
        print("Победил:")
        attacks.info_unit()
        break
