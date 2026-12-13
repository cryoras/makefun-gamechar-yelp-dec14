import os

# The L-block angle turns a universal Tetris panic-drop into the complaint,
# and "dropped again" doubles as both the game mechanic and a Yelp verdict.
# One star up front sets the frosty tone before the joke lands.
TEXT = "★☆☆☆☆ He spun me, the L-block, 11 times, panicked, and dropped me beside the one gap I was literally shaped to fill. Would not be dropped again."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
