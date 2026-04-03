import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import torch
import heapq

from cube.cube import Cube
from model.heuristic_model import HeuristicNet


model = HeuristicNet()
model.load_state_dict(torch.load("heuristic_model.pth"))
model.eval()


moves = ["R","R'","U","U'","F","F'","L","L'","D","D'","B","B'"]


def heuristic(state):

    x = torch.tensor(state, dtype=torch.float32)

    with torch.no_grad():

        h = model(x)

    return float(h)


def astar(start_cube):

    visited = set()

    pq = []

    heapq.heappush(pq,(0,start_cube.state,[]))

    while pq:

        cost,state,path = heapq.heappop(pq)

        state_tuple = tuple(state)

        if state_tuple in visited:
            continue

        visited.add(state_tuple)

        cube = Cube()
        cube.state = list(state)

        if cube.is_solved():
            return path

        for move in moves:

            new_cube = Cube()
            new_cube.state = list(state)

            new_cube.apply_move(move)

            new_state = new_cube.state

            g = len(path) + 1
            h = heuristic(new_state)

            f = g + h

            heapq.heappush(pq,(f,new_state,path+[move]))

    return None