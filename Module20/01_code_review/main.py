students = {
    1: {
        'name': 'Bob',
        'surname': 'Vazovski',
        'age': 23,
        'interests': ['biology, swimming']
    },
    2: {
        'name': 'Rob',
        'surname': 'Stepanov',
        'age': 24,
        'interests': ['math', 'computer games', 'running']
    },
    3: {
        'name': 'Alexander',
        'surname': 'Krug',
        'age': 22,
        'interests': ['languages', 'health food']
    }
}


def fun_stud(study):
    interests = []
    stud_pairs = []
    cnt = 0
    for i, j in study.items():
        stud_pairs.append((i, j.get("age")))
        interests += j.get('interests')
        cnt += len(j.get('surname'))
    return set(interests), cnt, stud_pairs

my_lst, count, pairs = fun_stud(students)

print(f"Список пар 'ID студента — возраст': {pairs}"
      f"\nПолный список интересов всех студентов: {my_lst}"
      f"\nОбщая длина всех фамилий студентов: {count}")


