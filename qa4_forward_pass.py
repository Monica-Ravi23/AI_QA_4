# Activation function
def relu(x):
    return max(0, x)

# -------- Input layer --------
inputs = [1.0, 2.0]
print("Inputs:", inputs)

# -------- Hidden layer --------
weights_hidden = [
    [0.5, -0.6],
    [0.8,  0.2]
]
bias_hidden = [0.1, 0.2]

hidden_input = []
hidden_output = []

for j in range(2):
    z = inputs[0] * weights_hidden[0][j] + inputs[1] * weights_hidden[1][j] + bias_hidden[j]
    hidden_input.append(z)
    hidden_output.append(relu(z))

print("\n--- Hidden Layer ---")
print("Hidden input (before activation):", hidden_input)
print("Hidden output (after ReLU):", hidden_output)

# -------- Output layer --------
weights_output = [0.4, 0.9]
bias_output = 0.3

final_input = hidden_output[0] * weights_output[0] + hidden_output[1] * weights_output[1] + bias_output
final_output = relu(final_input)

print("\n--- Output Layer ---")
print("Final input (before activation):", final_input)
print("Final output (after ReLU):", final_output)