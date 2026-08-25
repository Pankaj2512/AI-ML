# 🌐 LLM 3D Architecture Visualization

An interactive, 3D animated walkthrough of the internal mathematical operations, tensor flows, and layers of a Large Language Model (GPT-style Decoder Transformer).

---

## 🔗 Interactive Visualizer Link

👉 **[LLM 3D Interactive Visualization (by Brendan Bycroft)](https://bbycroft.net/llm)**

**URL**: `https://bbycroft.net/llm`

---

## 🔍 What You Can Explore in the 3D Model:

1. **Tokenization & Embedding Lookup**:
   - Converting raw text characters into token IDs.
   - Vector table lookup mapping token IDs to high-dimensional embedding vectors ($d_{\text{model}}$).

2. **Positional Encoding & Residual Connections**:
   - Adding spatial/order signals to token embeddings.
   - Skip connections preserving foundational representations across transformer layers.

3. **Layer Normalization (LayerNorm / RMSNorm)**:
   - Stabilizing activations and standardizing variance across hidden dimensions.

4. **Multi-Head Self-Attention (Q, K, V)**:
   - Query ($Q$), Key ($K$), and Value ($V$) linear projection matrix transformations.
   - Scaled dot-product attention score computation:
     $$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$
   - Causal masking preventing attention to future tokens.

5. **Multi-Layer Perceptron (Feedforward / MLP) Blocks**:
   - Expanding hidden dimensions (e.g. $4 \times d_{\text{model}}$) through non-linear activation functions (GELU / SwiGLU).

6. **Final Projection & Softmax Logits**:
   - De-embedding back into vocabulary space ($V_{\text{size}}$).
   - Computing probability distributions over the next token candidates.

---

*Curated by [Pankaj Kumar](https://github.com/Pankaj2512) | AI & Automation Engineer at State Street*
