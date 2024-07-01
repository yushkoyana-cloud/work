films = ['Крепкий орешек', 'Назад в будущее', 'Таксист',
         'Леон', 'Богемская рапсодия', 'Город грехов',
         'Мементо', 'Отступники', 'Деревня']
new_films = []

quantity = int(input("Сколько фильмов хотите добавить: "))
for _ in range(quantity):
    why_films = input("Введите название фильма: ")

    if why_films not in films:
        print("Ошибка: фильма", why_films, "у нас нет :(")
    else:
        new_films.append(why_films)

print("Ваш список любимых фильмов:", ', '.join(new_films), end=" ")  # так тоже можно
