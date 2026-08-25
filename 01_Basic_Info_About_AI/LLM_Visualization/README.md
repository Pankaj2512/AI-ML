# 🌐 3D Interactive LLM Architecture & Tensor Flow Visualizer

A comprehensive, animated 3D visualization that walks through every computational step, tensor transformation, and neural layer inside a modern autoregressive Large Language Model (GPT-style Decoder Transformer).

---

## 🔗 Interactive Visualizer Link

👉 **[LLM 3D Interactive Visualization (by Brendan Bycroft)](https://bbycroft.net/llm)**

**URL**: `https://bbycroft.net/llm`

---

## 📖 Description & Architectural Walkthrough

This interactive tool visualizes the exact forward pass of a transformer model in full 3D space, showing how raw text is transformed into token vectors, propagated through attention blocks, and decoded back into next-token probability distributions.

### Key Architectural Stages Demonstrated:

1. **Tokenization & Embedding Layer**:
   - Discretizes input strings into vocabulary token IDs.
   - Maps each token ID to a continuous high-dimensional vector in embedding space ($d_{\text{model}}$).

2. **Positional Encoding & Residual Streams**:
   - Injects token order/spatial information into embeddings.
   - Utilizes residual skip-connections ($x + \text{SubLayer}(x)$) to maintain gradient flow and preserve earlier layer representations.

3. **Layer Normalization (LayerNorm / RMSNorm)**:
   - Standardizes the mean and variance across feature dimensions to prevent activation explosion and stabilize deep training.

4. **Multi-Head Self-Attention ($Q, K, V$)**:
   - Computes linear projections: Query ($Q$), Key ($K$), and Value ($V$).
   - Calculates dynamic scaled dot-product attention scores across all token pairs:
     $$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$
   - Applies causal masking to prevent tokens from attending to future positions.

5. **Multi-Layer Perceptron (Feedforward / MLP) Blocks**:
   - Projects hidden representations into higher-dimensional space (e.g. $4 \times d_{\text{model}}$) through non-linear activation functions (GELU, SwiGLU).
   - Functions as key-value memory stores of factual knowledge.

6. **Logits & Autoregressive Sampling**:
   - De-embeds final layer representations into full vocabulary space ($V_{\text{size}}$).
   - Applies Softmax with Temperature scaling to sample the next token, appending it back into the context window iteratively.

---

*Curated by [Pankaj Kumar](https://github.com/Pankaj2512) | AI & Automation Engineer at State Street*
