"""
python main.py:
start new game

python main.py -l:
load game

one game or more? -l save_20260517.sav
"""

from game import Game


def main():
    game = Game()
    game.play()


if __name__ == "__main__":
    main()
