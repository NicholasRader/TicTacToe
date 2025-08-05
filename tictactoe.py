import numpy as np
import random
import pickle

class TicTacToe:
    def __init__(self):
        self.board = np.zeros((3, 3), dtype=int)
        self.current_player = 1
        self.winner = None

    def print_board(self):
        count = 0
        for row in self.board:
            print(" | ".join(["X" if cell == 1 else "O" if cell == -1 else " " for cell in row]))
            if count < 2:
                print("-" * 9)
            count += 1

    def available_moves(self):
        return [(i, j) for i in range(3) for j in range(3) if self.board[i][j] == 0]

    def make_move(self, move):
        if self.board[move[0]][move[1]] == 0:
            self.board[move[0]][move[1]] = self.current_player
            self.current_player *= -1
            return True
        else:
            return False

    def check_winner(self):
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != 0:
                self.winner = self.board[i][0]
                return True
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != 0:
                self.winner = self.board[0][i]
                return True
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != 0:
            self.winner = self.board[0][0]
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != 0:
            self.winner = self.board[0][2]
            return True
        if len(self.available_moves()) == 0:
            self.winner = 0
            return True
        return False

game = TicTacToe()
while not game.check_winner():
    game.print_board()
    if game.current_player == 1:
        print("Your turn (X):")
        while True:
            try:
                row = int(input("Enter row (0-2): "))
                col = int(input("Enter column (0-2): "))
                if (row, col) in game.available_moves():
                    break
                else:
                    print("Invalid move. Try again.")
            except ValueError:
                print("Invalid input. Please enter integers.")
        game.make_move((row, col))
    else:
        print("Computer's turn (O):")
        with open('mlp_tictactoe.pkl', 'rb') as file:
            loaded_model = pickle.load(file)
        board_flat = game.board.flatten()
        move_probabilities = loaded_model.predict([board_flat])[0]
        best_move_index = np.argmax(move_probabilities)
        row, col = divmod(best_move_index, 3)
        game.make_move((row, col))
game.print_board()
if game.winner == 1:
    print("Congratulations! You win!")
elif game.winner == -1:
    print("Computer wins!")
else:
    print("It's a draw!")