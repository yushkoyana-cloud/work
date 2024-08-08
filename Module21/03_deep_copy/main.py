import copy


def deep_copy(obj):
    if isinstance(obj, (int, float, bool, str)):
        return obj
    elif isinstance(obj, list):
        return [deep_copy(item) for item in obj]
    elif isinstance(obj, dict):
        return {key: deep_copy(value) for key, value in obj.items()}
    else:
        return copy.deepcopy(obj)


def find_key(site, product):
    if "body" in site:
        site["body"] = f"У нас самая низкая цена на {product}"
    for clef, value in site.items():
        if isinstance(value, dict):
            find_key(value, product)


site = {
    'html': {
        'head': {
            'title': 'Куплю/продам телефон недорого'
        },
        'body': {
            'h2': 'У нас самая низкая цена на iphone',
            'div': 'Купить',
            'p': 'продать'
        }
    }
}

quantity = int(input("Сколько сайтов: "))
list_site = []
list_site.append("Сайт для Iphone:")
list_site.append(site)
for i in range(quantity):
    site_copy = deep_copy(site)
    product = input("Введите название продукта для нового сайта: ")
    find_key(site_copy, product)
    list_site.append(f"Сайт для {product}:")
    list_site.append(site_copy)

for j in list_site:
    print(j)