def caesars_cipher(question_1, shift_1):
    char_list = [(alphabet[(alphabet.index(sim) + shift_1) % 33] if sim != " " else " ") for sim in question_1]
    new = ""
    for sim_2 in char_list:
        new += sim_2
    return new


alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
question = input("Введите строку: ")
shift = int(input("Введите число сдвига: "))
output = caesars_cipher(question, shift)

print("Зашифрованная строка:", output)
