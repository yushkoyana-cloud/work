def find_key(site, key, depth, count = 1):
	if count == depth:
		return site.get(key)
	if key in site:
		return site.get(key)
	else:
		for clef, value in site.items():
			if isinstance(value, dict):
				result = find_key(value, key, depth, count + 1)
				if result is not None:
					return result
site = {
	'html': {
		'head': {
			'title': 'Мой сайт'
		},
		'body': {
			'h2': 'Здесь будет мой заголовок',
			'div': 'Тут, наверное, какой-то блок',
			'p': 'А вот здесь новый абзац'
		}
	}
}
print(site)
key = input("Введите ключ поиска: ")
depth = 5
question = input("Хотите ввести максимальную глубину? Y/N: ")
if question.lower() == 'y':
    depth = int(input("Введите глубину поиска: "))
print(find_key(site, key, depth))

