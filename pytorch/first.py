import torch
import torch.nn as nn

X = torch.tensor([[1.0], [2.0], [3.0], [4.0]])
y = torch.tensor([[3.0], [5.0], [7.0], [9.0]])

class LinearRegressionModel(nn.Module):
    def __init__(self):
        super().__init__()
        # 1 input feature, 1 output feature
        self.linear = nn.Linear(1, 1)

    def forward(self, x):
        return self.linear(x)

model = LinearRegressionModel()

criterion = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)  # Stochastic Gradient Descent

epochs = 500
for epoch in range(epochs):
    model.train()  # Set model to training mode
    
    y_pred = model(X)
    loss = criterion(y_pred, y)
    
    optimizer.zero_grad()  # Clear previous gradients
    loss.backward()        # Calculate new gradients
    optimizer.step()       # Update model weights
    
    if (epoch + 1) % 100 == 0:
        print(f"Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}")

# 5. Test the model (Inference)
model.eval()  # Set model to evaluation mode
with torch.no_grad():  # Disable gradient calculation for faster inference
    test_input = torch.tensor([[5.0]])
    prediction = model(test_input)
    print(f"\nPrediction for x = 5.0: {prediction.item():.4f} (Expected: 11.0)")
