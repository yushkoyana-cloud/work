def pro_sum(*args, result=0):
    for elem in args:
        if isinstance(elem, int | float):
            result += elem
        if isinstance(elem, list | tuple | set):
            result += pro_sum(*elem)
        if isinstance(elem, dict):
            for value in elem.values():
                if isinstance(value, int | float):
                    result += value
                else:
                    result += pro_sum(*value)

    return result


print(pro_sum([[1, 2, [3]], [1], 3]))
print(pro_sum(1, 2, 3, 4, 5))
