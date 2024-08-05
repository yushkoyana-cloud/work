def isprime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def integrated_object(object):
    return [j for i, j in enumerate(object) if isprime(i)]


print(integrated_object([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
print(integrated_object('О Дивный Новый мир!'))
print(integrated_object((1, 2, 3, 4, 5, 6, 7)))
print(integrated_object({1: 1, 2: 2, 3: 3, 4: 4}))
