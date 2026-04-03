import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from cube.cube import Cube
from cube.scramble import scramble_cube


def generate_dataset(samples=5000):

    states = []
    distances = []

    for i in range(samples):

        cube = Cube()

        depth = (i % 20) + 1

        scramble_cube(cube, depth)

        states.append(cube.state.copy())
        distances.append(depth)

    df = pd.DataFrame({
        "state": states,
        "distance": distances
    })

    df.to_csv("cube_dataset.csv", index=False)

    print("Dataset generated:", len(df))


if __name__ == "__main__":
    generate_dataset()