import random

moves = ["R","R'","U","U'","F","F'","L","L'","D","D'","B","B'"]

def scramble_cube(cube, n=20):

    sequence = []

    for _ in range(n):

        move = random.choice(moves)

        cube.apply_move(move)

        sequence.append(move)

    return sequence