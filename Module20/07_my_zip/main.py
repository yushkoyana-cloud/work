text = "abcd"
my_tuple = (10, 20, 30, 40)
print(f"Строка: {text}")
print(f"Кортеж чисел: {my_tuple}")
print("\nРезультат:")
print((value_text, value_tuple) for index_text, value_text in enumerate(text) for index_tuple, value_tuple in
      enumerate(my_tuple) if index_text == index_tuple)
for index_text, value_text in enumerate(text):
    for index_tuple, value_tuple in enumerate(my_tuple):
        if index_text == index_tuple:
            print(f"('{value_text}', {value_tuple})")
