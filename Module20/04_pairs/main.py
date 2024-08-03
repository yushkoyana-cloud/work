original_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

def get_even_numbers(numbers):
    return numbers % 2 == 0

new_list1 = [(original_list[i-1],j) for i, j in enumerate(original_list) if not get_even_numbers(i)]
new_list2 = [(original_list[i-1], original_list[i]) for i in range(len(original_list)) if not get_even_numbers(i)]
new_list3 = [tuple(original_list[j-1:j+1]) for j in range(len(original_list)) if not get_even_numbers(j)]

print(f"Вариант 1, получаем индекс и значение: {new_list1}")
print(f"Вариант 2, полчаем значение по индексу: {new_list2}")
print(f"Вариант 3, получаем значение срезом: {new_list3}")
