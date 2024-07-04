violator_songs = [
    ['World in My Eyes', 4.86],
    ['Sweetest Perfection', 4.43],
    ['Personal Jesus', 4.56],
    ['Halo', 4.9],
    ['Waiting for the Night', 6.07],
    ['Enjoy the Silence', 4.20],
    ['Policy of Truth', 4.76],
    ['Blue Dress', 4.29],
    ['Clean', 5.83]
]
question = -1
words = ""

while question != 0:
    question = int(input("Сколько песен выбрать? Для выхода введите 0: "))
    summ = 0
    for i_num in range(question):
        print("Название", i_num + 1, "- й песни: ", end=" ")
        words = input()
        for i_num in range(len(violator_songs)):
            if violator_songs[i_num][0] == words:
                summ += violator_songs[i_num][1]

    print("Общее время звучания песен: ", summ, "минуты")
