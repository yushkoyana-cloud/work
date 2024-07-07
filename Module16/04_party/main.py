guests = ['Петя', 'Ваня', 'Саша', 'Лиза', 'Катя']
question = ""

while question != "пора спать":
    print("Сейчас на вечеринке", len(guests), "человек: ", guests)
    question = input("Введите: Гость пришeл / ушeл или пора спать? ")
    if question == "пришел" and len(guests) == 6:
        print("Прости", question_name, "но мест нет.")
    elif question == "пришел":
        question_name = input("Имя гостя: ")
        guests.append(question_name)
        print("Привет,", question_name, "!")
    elif question == "ушел":
        question_name = input("Имя гостя: ")
        guests.remove(question_name)
        # TODO если имя окажется недопустимым, произойдёт ошибка. Добавьте проверку not in на наличие имени в списке
        print("Пока", question_name, "!")
    elif question == "пора спать":
        print("Вечеринка закончилась, все легли спать.")
        break
