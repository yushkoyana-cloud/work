class Cell:

    def check_list(array, index):
        if array[index] == 0:
            return True
        else:
            return False


class Board:
    list_board = [0, 0, 0, 0, 0, 0, 0, 0, 0]


class Player:

    def __init__(self, name, cell_id):
        self.name = name
        self.cell_id = cell_id

    def info(self):
        print(f"Игрок: {self.name}, клетка: {self.cell_id + 1}")


class Game:

    def __init__(self, array_player, board):
        self.state = True
        self.array_player = array_player
        self.board = board

    def play_game(self):
        while self.state:
            for player in self.array_player:
                if self.state == False:
                    break
                while True:
                    print(f"Игрок {player.name}, ваш ход. Введите номер клетки:")
                    cell_id = int(input()) - 1
                    if Cell.check_list(self.board.list_board, cell_id):
                        player.cell_id = cell_id
                        self.board.list_board[cell_id] = player
                        if Game.check_winner(self.board.list_board, player):
                            print(f"Игрок {player.name} победил!")
                            self.state = False
                            break
                        else:
                            if not 0 in self.board.list_board:
                                self.state = False
                                print("У вас ничья")
                        break
                    else:
                        print("Клетка занята. Попробуйте еще раз.")

    def check_winner(list_board, player):
        # Проверка на победу по горизонталям
        for i in range(0, 9, 3):
            if list_board[i] == list_board[i + 1] == list_board[i + 2] == player:
                print("Победа по горизонталям")
                return True

        # Проверка на победу по вертикали
        for i in range(3):
            if list_board[i] == list_board[i + 3] == list_board[i + 6] == player:
                print("Победа по вертикали")
                return True

        # Проверка на победу по диагоналям
        if (list_board[0] == list_board[4] == list_board[8] == player) or (
                list_board[2] == list_board[4] == list_board[6] == player):
            print("Победа по диагонали")
            return True


player1 = Player("Василий", 0)
player2 = Player("Игорь", 0)
array_player = [player1, player2]
game = Game(array_player, Board())
while True:
    print("Выберите действие: \n1. Сыграть \n2. Выйти")
    play_choice = int(input("Ваш выбор: "))
    if play_choice == 1:
        game.play_game()
    else:
        break
