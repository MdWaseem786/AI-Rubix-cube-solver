from cube.moves import *

class Cube:

    def __init__(self):

        self.state = [
            0,0,0,0,0,0,0,0,0,
            1,1,1,1,1,1,1,1,1,
            2,2,2,2,2,2,2,2,2,
            3,3,3,3,3,3,3,3,3,
            4,4,4,4,4,4,4,4,4,
            5,5,5,5,5,5,5,5,5
        ]

    def display(self):
        print(self.state)

    def is_solved(self):

        for i in range(0,54,9):

            face = self.state[i:i+9]

            if len(set(face)) != 1:
                return False

        return True

    def apply_move(self, move):

        if move == "R":
            self.state = move_R(self.state)

        elif move == "R'":
            self.state = move_R_prime(self.state)

        elif move == "U":
            self.state = move_U(self.state)

        elif move == "U'":
            self.state = move_U_prime(self.state)

        elif move == "F":
            self.state = move_F(self.state)

        elif move == "F'":
            self.state = move_F_prime(self.state)

        elif move == "L":
            self.state = move_L(self.state)

        elif move == "L'":
            self.state = move_L_prime(self.state)

        elif move == "D":
            self.state = move_D(self.state)

        elif move == "D'":
            self.state = move_D_prime(self.state)

        elif move == "B":
            self.state = move_B(self.state)

        elif move == "B'":
            self.state = move_B_prime(self.state)