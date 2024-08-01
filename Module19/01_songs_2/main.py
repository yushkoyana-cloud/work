violator_songs = {
    'World in My Eyes': 4.86,
    'Sweetest Perfection': 4.43,
    'Personal Jesus': 4.56,
    'Halo': 4.9,
    'Waiting for the Night': 6.07,
    'Enjoy the Silence': 4.20,
    'Policy of Truth': 4.76,
    'Blue Dress': 4.29,
    'Clean': 5.83
}
count = 0
count_songs = int(input("Введите количество пеcен: "))
for i in range(count_songs):
    songs = input("Введите название песни: ")
    if violator_songs.get(songs):
        count += violator_songs.get(songs)
print(f"Время звучания песен '{round(count, 3)}' минуты")
