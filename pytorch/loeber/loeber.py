import torch
import torch.nn as nn

X = torch.tensor([1, 2, 3, 4].reshape(-1, 1), dtype=torch.float32)
Y = torch.tensor([2, 4, 6, 8], dtype=torch.float32)

model = nn.Linear()

print(f"Prediction before training: f(5) = {forward(5):.3f}")

learning_rate = 0.01
n_iters = 100

loss = nn.MSELoss()
optimizer = torch.optim.SGD([w], lr=learning_rate)

for epoch in range(n_iters):
    y_pred = forward(X)

    l = loss(Y, y_pred)

    l.backward()

    optimizer.step()

    optimizer.zero_grad()

    if epoch % 20 == 0:
        print(f"epoch {epoch}: w = {w:.3f}, loss = {l:.8f}")

print(f"Prediction after trainig: f(5) = {forward(5):.3f}")