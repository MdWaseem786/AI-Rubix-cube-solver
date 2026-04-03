import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import torch
import pandas as pd
import ast

from model.heuristic_model import HeuristicNet

data = pd.read_csv("cube_dataset.csv")

states = []
distances = []

for _,row in data.iterrows():

    states.append(ast.literal_eval(row["state"]))
    distances.append(row["distance"])

X = torch.tensor(states, dtype=torch.float32)
y = torch.tensor(distances, dtype=torch.float32)

model = HeuristicNet()

loss_fn = torch.nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

epochs = 30

for epoch in range(epochs):

    pred = model(X).squeeze()

    loss = loss_fn(pred,y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    print("Epoch",epoch,"Loss",loss.item())

torch.save(model.state_dict(),"heuristic_model.pth")

print("Model saved")