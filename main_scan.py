from vision.cube_scanner import scan_cube
from utils.vision_to_state import cube_data_to_string
from solver.kociemba_solver import solve_cube

cube_data = scan_cube()

cube_string = cube_data_to_string(cube_data)

print("Cube String:", cube_string)

solution = solve_cube(cube_string)

print("Solution:", solution)