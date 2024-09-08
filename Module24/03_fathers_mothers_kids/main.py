def get_status(value):
    status = {
        1: "Агресивен",
        2: "Спокоен",
        3: "Голоден",
        4: "Не голоден",
    }
    return status.get(value, "Неизвестное состояние")


class Parent:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.count_children = []

    def add_child(self, child):
        if not self.age - child.age < 16:
            self.count_children.append(child)

    def info(self):
        print("_" * 20)
        print(f"\nРодитель: {self.name} \nВозраст: {self.age}")
        print(f"Список детей:")
        for i in self.count_children:
            print(Child.info(i))
        print("_" * 20)

    def parent_can(self):
        while True:
            print(f"\nВыберете действие: "
                  f"\n1 - Сообщить информацию о себе"
                  f"\n2 - Успокоить ребёнка"
                  f"\n3 - Покормить ребёнка"
                  f"\n4 - Выйти")
            choice = int(input("Ваш выбор: "))
            if choice == 1:
                Parent.info(self)
            elif choice == 2:
                choice_child = int(input("Выберите ребенка: ")) - 1
                print(f"\nВыберете состояние спокойствия:"
                      f"\n1 - 'Агресивный'"
                      f"\n2 - 'Спокойный'")
                choice_calm = int(input("Ваш выбор: "))
                Child.set_calm(self.count_children[choice_child], get_status(choice_calm))

            elif choice == 3:
                choice_child = int(input("Выберите ребенка: ")) - 1
                print(f"\nВыберете состояние голода: "
                      f"\n1 - 'Голодный'"
                      f"\n2 - 'Не голодный'")
                choice_hunger = int(input("Ваш выбор: "))
                Child.set_hunger(self.count_children[choice_child], get_status(choice_hunger + 2))
            else:
                break


class Child:
    def __init__(self, name, age, state_calm, state_hunger):
        self.name = name
        self.age = age
        self.state_calm = state_calm
        self.state_hunger = state_hunger

    def set_calm(self, state_calm):
        self.state_calm = state_calm

    def set_hunger(self, state_hunger):
        self.state_hunger = state_hunger

    def info(self):
        return (f"\nИмя: {self.name}, \nВозраст: {self.age}, \nСостояние спокойствия: {self.state_calm}, "
                f"\nСостояние голода: {self.state_hunger}")


new_parent = Parent("Ярослав", 35)
new_child = Child("Кира", 10, "Спокойная", "Голодная")
Parent.add_child(new_parent, new_child)
new_child = Child("Мия", 1, "Спокойная", "Голодная")
Parent.add_child(new_parent, new_child)

new_parent.parent_can()
