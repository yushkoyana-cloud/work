def get_sage_sqrt(self):
    try:
        return round(self ** 0.5, 2)
    except Exception as exc:
        return f"Ошибка: {exc}"


numbers = [16, 25, -9, 0, 4.5, "abc", 36, 49, 81]
for number in numbers:
    result = get_sage_sqrt(number)
    print(f"Квадратный корень numbers {number}: {result}")
