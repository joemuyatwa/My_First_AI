import torch
import torch.nn as nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

# 1. DATA: each row is [study hours, classes attended out of 10]
# The first 16 rows are for training, the last 4 are kept for testing
inputs = torch.tensor([
    [1, 3], [2, 4], [3, 5], [3, 7], [4, 6], [4, 5], [5, 7], [6, 8],
    [6, 9], [7, 7], [8, 10], [9, 9], [10, 10], [1, 8], [3, 9], [6, 5],
    [2, 6], [8, 8], [5, 6], [7, 9],            # test rows
], dtype=torch.float32)

# 1 = pass, 0 = fail (same order as the rows above)
labels = torch.tensor([
    [0], [0], [0], [0], [0], [0], [1], [1],
    [1], [1], [1], [1], [1], [0], [1], [0],
    [0], [1], [0], [1],                        # test labels
], dtype=torch.float32)

# 2. SPLIT into training and test data
train_x, test_x = inputs[:16], inputs[16:]
train_y, test_y = labels[:16], labels[16:]

# 3. MODEL: one layer that takes 2 numbers and gives 1 score
model = nn.Linear(2, 1)
loss_function = nn.BCEWithLogitsLoss()               # measures how wrong the model is
optimizer = torch.optim.Adam(model.parameters(), lr=0.1)  # improves the model

# 4. TRAIN: repeat 300 times
losses = []
for epoch in range(300):
    optimizer.zero_grad()                            # clear the last step
    prediction = model(train_x)                      # make predictions
    loss = loss_function(prediction, train_y)        # how wrong were they?
    loss.backward()                                  # work out how to improve
    optimizer.step()                                 # improve the model
    losses.append(loss.item())                       # save loss for the graph

# 5. TEST on rows the model has never seen
with torch.no_grad():
    scores = model(test_x)
    guesses = (torch.sigmoid(scores) > 0.5).float()  # above 0.5 means pass
    accuracy = (guesses == test_y).float().mean().item()
print("Test accuracy:", accuracy * 100, "%")

# 6. LOSS CURVE
plt.plot(losses)
plt.title("Loss curve")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.savefig("loss_curve.png")
plt.show()

# 7. SAVE the model
torch.save(model.state_dict(), "model.pth")
print("Model saved as model.pth")