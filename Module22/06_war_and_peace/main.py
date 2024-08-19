import zipfile
import os
from pprint import pprint

with zipfile.ZipFile('voina-i-mir.zip', 'r') as zip_ref:
    zip_ref.extractall('unpacked_files')

zip_dict = dict()
for i_file in os.listdir('unpacked_files'):
    full_path = os.path.join('unpacked_files', i_file)
    file = open(full_path, 'r', encoding='utf-8')
    for i_line in file:
        info = i_line.split()
        for j_line in info:
            for j_text in j_line:
                if j_text.isalpha():
                    if zip_dict.get(j_text):
                        zip_dict[j_text] += 1
                    else:
                        zip_dict[j_text] = 1
    file.close()
sorted(zip_dict.items(), key=lambda item: item[1], reverse=True)
# NOTE сортировка должна быть выполнена сначала по убыванию доли, потом по алфавиту
pprint(zip_dict)  # так тоже можно
