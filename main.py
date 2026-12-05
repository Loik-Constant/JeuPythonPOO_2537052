from game import Game


def main():
    game = Game(
        width=1100,
        height=600,
        fps=60
    )
    game.begin()

if __name__ == "__main__":
    main()