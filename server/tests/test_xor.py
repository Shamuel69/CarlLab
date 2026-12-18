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

def gabagoo(input_data, weights, biases, activation_function='sigmoid'):
    all_z_outputs = []
    all_activated_values = []
    
    for i in range(input_data.shape[0]):
        # print(f"Input: {input_data[i]}, Target: {y[i]} \n")
        hidden_layer = []
        z_outputs = []
        for neuron_idx in range(weights.shape[1]):
            neuron_output_row = 0
            for input_idx in range(weights.shape[0]):
                # print(f"Input: {input_data[i][input_idx]} Weight: {weights[input_idx][neuron_idx]} Bias: {biases[0][neuron_idx]}")
                neuron_output_row += input_data[i][input_idx] * weights[input_idx][neuron_idx]
                
            #to tell me when the last weight is printed so I can separate the rows of weights for each input
            neuron_output_row += biases[0][neuron_idx]

            #applies the non-activated outputs for gradient calculation
            z_outputs.append(neuron_output_row)
            
            if activation_function == 'relu':
                # ReLU activation function
                neuron_output_row = max(0, neuron_output_row)
            elif activation_function == 'sigmoid':
                # Sigmoid activation function
                neuron_output_row = 1 / (1 + np.exp(-neuron_output_row))
            

            # print("Neuron Output Row: ", neuron_output_row)
            hidden_layer.append(neuron_output_row)
            # print("\n ------------------------------------ \n")
        all_activated_values.append(hidden_layer)
        all_z_outputs.append(z_outputs)
    # print("Hidden Layer Activated Output: ", all_activated_values)
    # print("Hidden Layer Z Outputs: ", all_z_outputs)    
    # print("\n ==================================== \n")
    return {"hidden_layer": np.array(all_z_outputs), "activated_values": np.array(all_activated_values)}

def MSE(predictions, targets):
    # mse = 0
    # for (pred, target) in zip(predictions, targets):
    #     mse += (pred - target) ** 2
    #     print(f"Prediction: {pred}, Target: {target}")
    # print(f"MSE: {mse / len(predictions)}")

    return np.mean((predictions - targets) ** 2)

def calculate_hidden_error(weights, z2_output_error, hidden_layer_output):
    # Calculate the error for the hidden layer
    hidden_error = z2_output_error @ weights.T

    hidden_layer_error = hidden_error * (hidden_layer_output > 0)

    return hidden_layer_error

def calculate_output_gradient(prev_predictions, error):
    # Pass through numpy array to calculate the gradient of the output layer
    weight_derivative = prev_predictions.T @ error
    bias_derivative = np.sum(error, axis=0, keepdims=True)
    
    # print(f"Output Gradient: {weight_derivative, bias_derivative}")
    
    return weight_derivative, bias_derivative

def calculate_output_error(predictions, targets, batch_size):
    # Pass through numpy array to calculate the error between predictions and targets

    prediction_error = predictions - targets
    sigmoid_derivative = predictions * (1 - predictions)
    error = 2 * (prediction_error * sigmoid_derivative)/batch_size
    return error

def BIG_brain():
    hidden_layer1 = gabagoo(X, w1, b1, activation_function='relu')
    hidden_layer2 = gabagoo(np.array(hidden_layer1["activated_values"]), w2, b2, activation_function='sigmoid')

    prediction = hidden_layer2["activated_values"] 

    MSE_loss = MSE(prediction, y)

    z2_output_error = calculate_output_error(prediction, y, X.shape[0])
    weight2_derivative, bias2_derivative = calculate_output_gradient(hidden_layer1["activated_values"], z2_output_error)

    hidden_layer_error = calculate_hidden_error(w2, z2_output_error, hidden_layer1["hidden_layer"])
    weight1_derivative, bias1_derivative = calculate_output_gradient(X, hidden_layer_error)

    # print("MSE Loss: ", MSE_loss, "\n")
    # print("Output Error: ", z2_output_error, "\n")
    # print("Output Gradient: ", (weight2_derivative, bias2_derivative), "\n")
    # print("Hidden Layer Error: ", hidden_layer_error, "\n")
    # print("Hidden Layer Gradient: ", (weight1_derivative, bias1_derivative), "\n")



    return MSE_loss, ([weight1_derivative, weight2_derivative], [bias1_derivative, bias2_derivative])


def update_weights_and_biases(weights, biases, weight_derivatives, bias_derivatives, learning_rate):
    
    for i in range(len(weights)):
        weights[i] -= learning_rate * weight_derivatives[i]
        biases[i] -= learning_rate * bias_derivatives[i]

    return weights, biases

if __name__ == "__main__":
    learning_rate = 0.01
    epochs = 100000
    loss, gradients = BIG_brain()

    print("PLUM PUDDIN: ", loss, "\n\n weights1: ", gradients[0][0], "\n\n biases1: ", gradients[1][0], "\n\n weights2: ", gradients[0][1], "\n\n biases2: ", gradients[1][1])
    
    weights = [w1, w2]
    biases = [b1, b2]

    for epoch in range(epochs):
        loss, gradients = BIG_brain()

        weight_derivatives, bias_derivatives = gradients
    
        weights, biases = update_weights_and_biases(weights, biases, weight_derivatives, bias_derivatives, learning_rate)

        if epoch % 100 == 0:
            print(f"Epoch {epoch}/{epochs}, Loss: {loss}")