"""Entry for make.fun's "Cutest Dog Picture Showdown" bounty.

The program copies the entry picture to /output/entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The picture is the entry: a corgi puppy in a yellow raincoat splashing
    # in a puddle, resized to 832x832 PNG under the 1 MiB gate.
    shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
