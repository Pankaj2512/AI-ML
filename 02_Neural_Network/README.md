# 02. Neural Networks from Scratch: Mathematical Foundations & Optimization

This module covers the core mathematical mechanics of Artificial Neural Networks (ANNs), backpropagation calculus, activation functions, objective loss landscapes, and modern gradient descent optimization algorithms.

---

## 📑 Slide Deck & Code Implementations

- 📄 **[Neural_Networks_From_Scratch.pdf](./Neural_Networks_From_Scratch.pdf)**: 16:9 high-resolution widescreen presentation deck (15 comprehensive slides).
- 🌐 **[Neural_Networks_From_Scratch.html](./Neural_Networks_From_Scratch.html)**: Interactive browser slide deck.
- 🐍 **[neural_network_from_scratch.py](./neural_network_from_scratch.py)**: Standalone pure-Python & NumPy implementation training an MLP on non-linear XOR.
- ⚙️ **[build_presentation.py](./build_presentation.py)**: Python presentation generator script.

---

## 🧠 Core Mathematical Foundations

### 1. Anatomy of the Artificial Neuron (Perceptron)
An artificial neuron computes an affine linear combination followed by a non-linear activation $\sigma$:
$$\hat{y} = \sigma\left(\mathbf{w}^T \mathbf{x} + b\right) = \sigma\left(\sum_{i=1}^d w_i x_i + b\right)$$
- **Inputs ($\mathbf{x}$)**: High-dimensional feature vector.
- **Weights ($\mathbf{w}$)**: Learnable parameter vector representing signal importance.
- **Bias ($b$)**: Learnable scalar threshold shifting the decision plane.
- **Activation ($\sigma$)**: Non-linear function enabling curved decision boundaries.

---

### 2. The Linearity Collapse Problem
Stacking multiple linear layers without non-linear activations collapses into a single affine transformation:
$$\mathbf{z}_2 = \mathbf{W}_2(\mathbf{W}_1 \mathbf{x} + \mathbf{b}_1) + \mathbf{b}_2 = (\mathbf{W}_2 \mathbf{W}_1)\mathbf{x} + (\mathbf{W}_2 \mathbf{b}_1 + \mathbf{b}_2) = \mathbf{W}' \mathbf{x} + \mathbf{b}'$$
*Conclusion*: Stacking 100 consecutive linear layers is mathematically equivalent to a single linear layer. Non-linearities are strictly required to model complex functions.

---

### 3. Activation Functions & Universal Approximation
- **Universal Approximation Theorem**: A feedforward network with at least one non-linear hidden layer can approximate any continuous function on compact subsets of $\mathbb{R}^n$ to arbitrary precision $\epsilon > 0$.
- **Activation Spectrum**:
  - **Sigmoid**: $\sigma(z) = \frac{1}{1 + e^{-z}} \in (0, 1)$ (Outputs probabilities; susceptible to vanishing gradients).
  - **Tanh**: $\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}} \in (-1, 1)$ (Zero-centered).
  - **ReLU**: $\text{ReLU}(z) = \max(0, z)$ (Constant unit gradient for $z > 0$, enables deep models).
  - **Modern LLM Activations**:
    - **GELU**: $\text{GELU}(x) = x \cdot \Phi(x)$ (Used in BERT, GPT).
    - **SwiGLU**: $\text{SwiGLU}(x) = \text{Swish}_\beta(xW) \otimes xV$ (Used in LLaMA 3, Mistral, Claude).

---

### 4. Backpropagation & The Calculus Chain Rule
Error signals propagate backward through layers to compute exact partial derivatives for parameter updates:
$$\frac{\partial \mathcal{L}}{\partial w_{ij}^{(l)}} = \delta_i^{(l)} \cdot a_j^{(l-1)}$$
Where the layer delta $\delta^{(l)}$ is computed recursively:
$$\delta^{(l)} = \left(\mathbf{W}^{(l+1)T} \delta^{(l+1)}\right) \odot \sigma'\left(\mathbf{z}^{(l)}\right)$$

---

### 5. Gradient Descent & Modern Optimizers
- **Gradient Descent Update**:
  $$\mathbf{W}_{t+1} = \mathbf{W}_t - \eta \nabla_{\mathbf{W}} \mathcal{L}$$
- **SGD with Momentum**: Accumulates velocity to dampen oscillations across ravines:
  $$\mathbf{v}_t = \beta \mathbf{v}_{t-1} + (1 - \beta)\nabla \mathcal{L}$$
- **AdamW (Decoupled Weight Decay)**: The standard optimizer for frontier foundation models, ensuring proper regularization independently of adaptive learning rates:
  $$\theta_{t+1} = \theta_t - \eta \frac{\hat{m}_t}{\sqrt{\hat{v}_t} + \epsilon} - \eta \lambda \theta_t$$

---

### 6. The Standard 5-Step PyTorch Training Loop
```python
for x_batch, y_true in dataloader:
    # 1. Forward Pass
    y_pred = model(x_batch)
    
    # 2. Loss Computation
    loss = criterion(y_pred, y_true)
    
    # 3. Zero Gradients
    optimizer.zero_grad()
    
    # 4. Backward Pass (Backpropagation)
    loss.backward()
    
    # 5. Parameter Update
    optimizer.step()
```

---

*Curated by [Pankaj Kumar](https://github.com/Pankaj2512) | AI & Automation Engineer at State Street*
