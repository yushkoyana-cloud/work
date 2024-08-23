try:
    with (open("registrations.txt", "r", encoding="utf8") as registrations_file,
          open("registrations_bad.log", "w", encoding="utf8") as registrations_bad_file,
          open("registrations_good.log", "w", encoding="utf8") as registrations_good_file):
        for line in registrations_file:
            user_info = line.strip().split()
            try:
                if not len(user_info) == 3:
                    raise IndexError

                user_name = user_info[0]
                user_email = user_info[1]
                user_age = user_info[2]

                if not user_name.isalpha():
                    raise NameError
                if "@" not in user_email and "." not in user_email:  # NOTE правильная запись этого оператора
                    raise SyntaxError
                if not 10 <= int(user_age) <= 99:
                    raise ValueError

            except IndexError:
                registrations_bad_file.write(f"{line} В строке не присутствуют все три поля \n\n")

            except ValueError:
                registrations_bad_file.write(f"{line} Поле 'Возраст' НЕ является числом от 10 до 99 \n\n")

            except SyntaxError:
                registrations_bad_file.write(f"{line} Поле 'Имейл' НЕ содержит @ и . (точку) \n\n")

            except NameError:
                registrations_bad_file.write(f"{line} Поле 'Имя' не состоит только из букв \n\n")

            else:
                registrations_good_file.write(line)

except FileNotFoundError:
    print("Ошибка чтения файла")

finally:
    if registrations_file.closed:
        print("Файл завершился чтением")
