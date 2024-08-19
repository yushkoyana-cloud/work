file = open("text.txt", 'r', encoding='utf-8')

full_text = ""
for i_line in file:
    info = i_line.split()
    for j_line in info:
        full_text += j_line

file.close()

txt_dict = dict()
count_txt = 0
for i_text in full_text:
    i_text_low = i_text.lower()
    if i_text_low.isalpha():
        if txt_dict.get(i_text_low):
            txt_dict[i_text_low] += 1
        else:
            txt_dict[i_text_low] = 1
        count_txt += 1

file_answer = open("analysis.txt", "w")
for key_dict, dict_value in txt_dict.items():
    value_procent = round(int(dict_value) / count_txt, 3)
    file_answer.write(f"{str(key_dict)} {value_procent} \n")

file_answer.close()
