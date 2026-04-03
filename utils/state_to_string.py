def state_to_cube_string(state):

    color_map = {
        0: "U",
        1: "R",
        2: "F",
        3: "D",
        4: "L",
        5: "B"
    }

    cube_string = ""

    for sticker in state:

        cube_string += color_map[sticker]

    return cube_string