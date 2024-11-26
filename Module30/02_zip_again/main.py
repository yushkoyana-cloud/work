from typing import List

letters: List[str] = ['a', 'b', 'c', 'd', 'e']
numbers: List[int] = [1, 2, 3, 4, 5, 6, 7, 8]
if __name__== '__main__':
    result: List[tuple] = list(map(lambda num_str, nums_int: (num_str, nums_int), letters, numbers))
    print(result)
