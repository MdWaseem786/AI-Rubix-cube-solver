import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from cube.cube import Cube
from solver.astar_solver import astar


st.title("Rubik's Cube ML Solver")

st.write("Enter cube state colors")

colors = ["W","Y","R","O","B","G"]

cube_input = []

for i in range(54):

    color = st.selectbox(f"Sticker {i}", colors)

    cube_input.append(color)


if st.button("Solve Cube"):

    cube = Cube()

    color_map = {
        "W":0,
        "Y":1,
        "R":2,
        "O":3,
        "B":4,
        "G":5
    }

    cube.state = [color_map[c] for c in cube_input]

    solution = astar(cube)

    if solution:

        st.write("Solution Steps")

        for i,move in enumerate(solution):

            st.write(f"Step {i+1}: {move}")

    else:

        st.write("No solution found")