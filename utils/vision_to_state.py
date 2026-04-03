def cube_data_to_string(cube_data):

    order = ["U","R","F","D","L","B"]

    cube_string = ""

    for face in order:
        cube_string += "".join(cube_data[face])

    return cube_string