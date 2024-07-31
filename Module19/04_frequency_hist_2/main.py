text_input = input("Введите текст: ")
some_dict = dict()

for i in text_input:
    if some_dict.get(i):
        some_dict[i] += 1
    else:
        some_dict[i] = 1

for h in some_dict:
    print(f"{h} : {some_dict[h]}")

new_dect = dict()
for k in some_dict:
    if new_dect.get(some_dict[k]):
        new_dect[some_dict[k]].append(k)
    else:
        new_dect[some_dict[k]] = []
        new_dect[some_dict[k]].append(k)

print("Инвертированный словарь частот: ")

for j in new_dect:
    print(f"{j} : {new_dect[j]}")  # NOTE дополнительные скобки здесь не требуются
