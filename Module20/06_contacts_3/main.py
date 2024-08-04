def find_name(second_name, contacts_dict):
    list_name = []
    for i in contacts_dict:
        for j in i:
            if j.lower() == second_name:
                list_name.append((i[0], i[1], contacts_dict[i]))

    return list_name


def add_name(name, contacts_dict):
    list_name = name.split()
    if contacts_dict.get(tuple(list_name)) is not None:
        return f"Такой контакт уже есть. \nТекущий словарь контактов: {contacts_dict}"
    else:
        phone_number = input("Введите телефонный номер: ")
        contacts_dict[tuple(list_name)] = phone_number
        return f"Текущий словарь контактов: {contacts_dict}"


contacts_dict = dict()
while True:
    action = int(input("Введите номер действия: "
                       "\n1. Добавить контакт "
                       "\n2. Найти человека "
                       "\n3. Выйти "
                       "\n"))
    if action == 1:
        name = input("Введите имя и фамилию нового контакта (через пробел): ")
        print(add_name(name, contacts_dict))

    elif action == 2:
        second_name = input("Введите фамилию для поиска: ").lower()
        print(find_name(second_name, contacts_dict))

    elif action == 3:
        break
