from cube.cube import Cube
from cube.scramble import scramble_cube
from solver.kociemba_solver import solve_cube
from utils.state_to_string import state_to_cube_string

cube = Cube()

scramble = scramble_cube(cube,10)

print("Scramble:")
print(scramble)

cube_string = state_to_cube_string(cube.state)

solution = solve_cube(cube_string)

print("Solution:")
print(solution)