import torch
import torch.nn as nn
import torch.nn.functional as F
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data_raw = pd.read_csv("./london_houses_transformed.csv")


# data preprocessing
x = data_raw.drop('price', axis=1)
y = data_raw['price']

X_train_raw, X_test_raw, Y_train_raw, Y_test_raw = train_test_split(
    x.values, y.values, 
    test_size=0.2, 
    random_state=15
)

scaler_X = StandardScaler().fit(X_train_raw) # .fit() computes and stores mean and sd for each feature column in X
scaler_Y = StandardScaler().fit(Y_train_raw.reshape(-1, 1)) # .transform() scales X using .fit() values

price_mean = scaler_Y.mean_[0]
price_std = scaler_Y.scale_[0]

X_train = torch.FloatTensor(scaler_X.transform(X_train_raw))
X_test = torch.FloatTensor(scaler_X.transform(X_test_raw))
Y_train = torch.FloatTensor(scaler_Y.transform(Y_train_raw.reshape(-1, 1)))
Y_test = torch.FloatTensor(scaler_Y.transform(Y_test_raw.reshape(-1, 1)))


# model structure
class Model(nn.Module):
    def __init__(self, in_features=87, h1=64, h2=32, output_features=1):
        super().__init__()
        self.fc1 = nn.Linear(in_features, h1)
        self.fc2 = nn.Linear(h1, h2)
        self.out = nn.Linear(h2, output_features)

    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = self.out(x)

        return x

model = Model()


# loop
epochs = 30000
learning_rate = 0.01

optimiser = torch.optim.Adam(model.parameters(), learning_rate)
loss_func = nn.MSELoss()

for i in range(epochs):
    optimiser.zero_grad()
    y_pred = model.forward(X_train)
    loss = loss_func(y_pred, Y_train)

    if i % (1000) == 0:
        print(f'Epoch: {i} loss: {loss}')
    loss.backward()
    optimiser.step()

torch.save(model.state_dict(), 'model.pth')

# plot
predicted = model(X).detach().numpy()

plt.plot(X_numpy, y_numpy, 'ro')
plt.plot(X_numpy, predicted, 'b')