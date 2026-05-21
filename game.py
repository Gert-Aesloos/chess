import json
import re

from board import Board
from rule import Rule


class Game:
    def __init__(self):
        self.rule = Rule()
        self.board = Board(self.rule)
        self.board.set_up_board()
        self.current_player = "white"
        self.moves_list = []

    def save_game(self):
        game_state = {
            "current_player": self.current_player,
            "grid_data": self.board.serialize_grid(),
        }

        with open("save.json", "w") as file:
            json.dump(game_state, file)

    def load_game(self):
        try:
            with open("save.json", "r") as file:
                game_state = json.load(file)
                self.current_player = game_state["current_player"]
                self.board.deserialize_grid(game_state["grid_data"])
        except FileNotFoundError:
            print("No file found")

    def handle_input(self):
        while True:
            print(f"it is {self.current_player}'s turn")
            move = input("> ").strip()

            if not move:
                print("Enter move (e.g. Be5, Nc3)")
                continue

            match move:
                case "quit" | "exit":
                    exit()

                case "save":
                    self.save_game()

                case "load":
                    self.load_game()
                    self.board.print_board()
                    continue

                case "help":
                    print("Possible commands: chess move, save, load, quit, exit, help")

                case "o-o" | "0-0":  # King side
                    if self.board.castling("king", self.current_player):
                        break

                case "o-o-o" | "0-0-0":  # Queen side
                    if self.board.castling("queen", self.current_player):
                        break

                case _:
                    chess_move_pattern = r"^[KQRBN]?[a-h]?[1-8]?x?[a-h][1-8][+#]?$"

                    if not re.match(chess_move_pattern, move):
                        print(
                            "Not a valid chess move or command, type help for command list"
                        )
                        continue

                    if self.board.move_piece(move, self.current_player):
                        self.moves_list.append(move)
                        break

    def play(self):
        while True:
            self.board.print_board()
            self.handle_input()

            self.current_player = "white" if self.current_player == "black" else "black"
            if self.rule.is_in_check(self.current_player, self.board.grid):
                if not self.rule.has_legal_moves(self.current_player, self.board.grid):
                    winner = "white" if self.current_player == "black" else "black"
                    print(f"checkmate {winner} wins")
                    break

                else:
                    print(f"Check! {self.current_player} is under attack")


""""
> Be5
B -> bishop
e -> col[4]
5 -> row[4]
"""
