import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

print(f"X shape: {X.shape}")
print(f"y shape: {y.shape}")

input_neurons = 2
hidden_neurons = 4
output_neurons = 1

w1 = np.random.rand(input_neurons, hidden_neurons)
b1 = np.zeros((1, hidden_neurons))

w2 = np.random.rand(hidden_neurons, output_neurons)
b2 = np.zeros((1, output_neurons))

print("W1:", w1.shape,)
print("b1:", b1.shape,)
print("W2:", w2.shape,)
print("b2:", b2.shape,)

def gabagoo(input_data, weights, biases):
    all_outputs = []
    for i in range(input_data.shape[0]):
        print(f"Input: {input_data[i]}, Target: {y[i]} \n")
        hidden_layer = []

        for neuron_idx in range(weights.shape[1]):
            neuron_output_row = 0
            for input_idx in range(weights.shape[0]):
                try:
                    # printing the corresponding input value for each weight in the row of weights and the corresponding bias for that neuron
                    print(f"Input: {input_data[i][input_idx]} Weight: {weights[input_idx][neuron_idx]} Bias: {biases[0][neuron_idx]}")
                    neuron_output_row += input_data[i][input_idx] * weights[input_idx][neuron_idx]
                except IndexError:
                    print(f"Input: {input_data[i]} Weight: {weights[input_idx][neuron_idx]} Bias: {biases[0][neuron_idx]}")
                    neuron_output_row += input_data[i] * weights[input_idx][neuron_idx]

                
                #to tell me when the last weight is printed so I can separate the rows of weights for each input
            neuron_output_row += biases[0][neuron_idx]

            # ReLU activation function
            neuron_output_row = max(0, neuron_output_row)

            print("Neuron Output Row: ", neuron_output_row)
            hidden_layer.append(neuron_output_row)
            print("\n ------------------------------------ \n")
        all_outputs.append(hidden_layer)
        
        print("Hidden Layer neuron: ", hidden_layer)
    print("Hidden Layer Output: ", all_outputs)
    print("\n ==================================== \n")
    return np.array(all_outputs)

def MSE(predictions, targets):
    mse = 0
    for (pred, target) in zip(predictions, targets):
        mse += (pred - target) ** 2
        print(f"Prediction: {pred}, Target: {target}")
    print(f"MSE: {mse / len(predictions)}")

    return np.mean((predictions - targets) ** 2)

def BIG_brain():
    hidden_layer1 = gabagoo(X, w1, b1)
    hidden_layer2 = gabagoo(np.array(hidden_layer1), w2, b2)
    prediction = 1 / (1 + np.exp(-hidden_layer2))  # Sigmoid activation function
    MSE_loss = MSE(prediction, y)
    print("MSE Loss: ", MSE_loss)
    return prediction

print(BIG_brain())
