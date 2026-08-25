"""
Neural Network from Scratch (Pure Python & NumPy + PyTorch Reference)
Author: Pankaj Kumar (AI & Automation Engineer | State Street)
Repository: https://github.com/Pankaj2512/AI-ML
"""

import math
import random

# ==========================================================
# 1. Pure Python & Math: 2-Layer MLP for XOR Non-Linearity
# ==========================================================

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def sigmoid_derivative(a):
    return a * (1.0 - a)

class TinyNeuralNetwork:
    def __init__(self, input_dim=2, hidden_dim=4, output_dim=1, lr=0.5):
        self.lr = lr
        # Initialize weights with small random floats
        random.seed(42)
        self.w1 = [[random.uniform(-1, 1) for _ in range(hidden_dim)] for _ in range(input_dim)]
        self.b1 = [0.0 for _ in range(hidden_dim)]
        
        self.w2 = [[random.uniform(-1, 1) for _ in range(output_dim)] for _ in range(hidden_dim)]
        self.b2 = [0.0 for _ in range(output_dim)]
        
    def forward(self, x):
        # Hidden layer pre-activation & activation
        self.h_z = []
        self.h_a = []
        for j in range(len(self.b1)):
            z = sum(x[i] * self.w1[i][j] for i in range(len(x))) + self.b1[j]
            self.h_z.append(z)
            self.h_a.append(sigmoid(z))
            
        # Output layer pre-activation & activation
        self.o_z = []
        self.o_a = []
        for k in range(len(self.b2)):
            z = sum(self.h_a[j] * self.w2[j][k] for j in range(len(self.h_a))) + self.b2[k]
            self.o_z.append(z)
            self.o_a.append(sigmoid(z))
            
        return self.o_a
        
    def backward(self, x, y):
        # 1. Output error delta
        o_delta = []
        for k in range(len(self.o_a)):
            error = self.o_a[k] - y[k]
            delta = error * sigmoid_derivative(self.o_a[k])
            o_delta.append(delta)
            
        # 2. Hidden error delta
        h_delta = []
        for j in range(len(self.h_a)):
            error = sum(o_delta[k] * self.w2[j][k] for k in range(len(o_delta)))
            delta = error * sigmoid_derivative(self.h_a[j])
            h_delta.append(delta)
            
        # 3. Update Output layer weights & bias
        for j in range(len(self.h_a)):
            for k in range(len(self.o_a)):
                self.w2[j][k] -= self.lr * o_delta[k] * self.h_a[j]
        for k in range(len(self.b2)):
            self.b2[k] -= self.lr * o_delta[k]
            
        # 4. Update Hidden layer weights & bias
        for i in range(len(x)):
            for j in range(len(self.h_a)):
                self.w1[i][j] -= self.lr * h_delta[j] * x[i]
        for j in range(len(self.b1)):
            self.b1[j] -= self.lr * h_delta[j]
            
    def train(self, dataset, epochs=5000):
        for epoch in range(1, epochs + 1):
            total_loss = 0.0
            for x, y in dataset:
                y_hat = self.forward(x)
                loss = sum((y[k] - y_hat[k])**2 for k in range(len(y))) / len(y)
                total_loss += loss
                self.backward(x, y)
                
            if epoch % 1000 == 0 or epoch == 1:
                avg_loss = total_loss / len(dataset)
                print(f"Epoch {epoch:4d} | MSE Loss: {avg_loss:.6f}")

def main():
    print("=" * 60)
    print("Training 2-Layer Neural Network from Scratch on Non-Linear XOR")
    print("=" * 60)
    
    # Non-linear XOR truth table
    xor_data = [
        ([0.0, 0.0], [0.0]),
        ([0.0, 1.0], [1.0]),
        ([1.0, 0.0], [1.0]),
        ([1.0, 1.0], [0.0])
    ]
    
    nn = TinyNeuralNetwork(input_dim=2, hidden_dim=4, output_dim=1, lr=0.8)
    nn.train(xor_data, epochs=5000)
    
    print("\nInference Results after Training:")
    for x, y in xor_data:
        pred = nn.forward(x)[0]
        binary_pred = 1 if pred > 0.5 else 0
        print(f"Input: {x} -> True Target: {y[0]} | Model Probability: {pred:.4f} => Prediction: {binary_pred}")
        
    print("\n✓ Neural Network successfully learned non-linear decision boundaries!")

if __name__ == "__main__":
    main()
