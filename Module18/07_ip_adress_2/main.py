true_address = False
while not true_address:
    ip = input("Введите IP: ")
    split_ip = ip.split('.')
    print_t = ''

    if not len(split_ip) == 4:
        print('IP Адрес должен состоять из 4 цифр повторите ввод')
        continue

    for x in split_ip:
        if x.isdigit():
            if 0 <= int(x) < 256:
                print_t = str('IP-адрес корректен')
                true_address = True
            elif int(x) > 255:
                print_t = " ".join([x, 'превышает 255'])
                true_address = False
                break
            elif int(x) < 0:
                print_t = " ".join([x, '- не целое число'])
                true_address = False
                break
        else:
            print_t = " ".join([x, '- не целое число'])
            true_address = False
            break

    print(print_t)
