import json


def unpackjson(key, data):
    '''Функция находит нужное значение по ключу.'''
    try:
        result = {key: data[key]}
        return result
    except KeyError:
        for element in data:
            if type(data[element]) is dict:
                if data[element][key]:
                    return {key: data[element][key]}
                else:
                    unpackjson(key, data[element])


def comparison(diff: list):
    '''Функция находит отличия в JSON-файлах по списку ключей.'''
    result = dict()

    with open('json_old.json', 'r', encoding='utf-8') as file:
        old_data = json.loads(file.read())
    with open('json_new.json', 'r', encoding='utf-8') as file:
        new_data = json.loads(file.read())

    for element in diff:
        if unpackjson(element, new_data) != unpackjson(element, old_data):
            result.update(unpackjson(element, new_data))

    return result


def main():
    '''Функция выводит полученные данные на экран и записывает в файл.'''
    diff_list = ["services", "staff", "datetime"]
    result = comparison(diff_list)
    print(result)
    with open('result.json', 'w') as file:
        json.dump(result, file, indent=4)


if __name__ == '__main__':
    main()
