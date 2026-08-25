# 01. Basic Info About AI: Foundations to Large Language Models

This module establishes the foundational principles of Artificial Intelligence, Machine Learning, Deep Learning, and Generative AI, taking you from first-principles definitions to the inner workings of Transformer-based Large Language Models.

---

## 📑 Slide Deck & Resources

- 📄 **[Basic_Info_About_AI.pdf](./Basic_Info_About_AI.pdf)**: 16:9 widescreen presentation deck.
- 🌐 **[Basic_Info_About_AI.html](./Basic_Info_About_AI.html)**: Interactive browser slide deck.
- 🧊 **[LLM 3D Visualization](./LLM_Visualization/)**: Interactive 3D visualizer of Transformer layers & tensor mechanics ([Direct Link](https://bbycroft.net/llm)).
- 🔓 **[Jailbreaking AI & Red Teaming](./Jailbreaking_AI/)**: Analysis of adversarial prompt attacks, alignment bypasses, and enterprise defense guardrails ([Plinius L1B3RT4S](https://github.com/elder-plinius/L1B3RT4S)).
- ⚙️ **[build_presentation.py](./build_presentation.py)**: Python generator script.

---

## 🧠 Core Topics & Theoretical Framework

### 1. Deconstructing Intelligence & Learning
- **Working Definition of Intelligence**: The capacity of an autonomous computational system to perceive context, generalize from experience, and execute goal-directed actions across high-dimensional, uncertain domains.
- **The Optimization Loop**:
  1. *Forward Pass*: Compute initial state with current weights $W$ and biases $b$.
  2. *Error Calculation*: Quantify deviation via an objective Loss Function $\mathcal{L}(\theta)$.
  3. *Credit Assignment*: Compute gradients using the chain rule ($\nabla_\theta \mathcal{L}$).
  4. *Parameter Update*: Step against the loss landscape via optimizers (AdamW, SGD).

### 2. Explicit vs. Implicit Knowledge
- **Explicit Knowledge**: Rule-codified, declarative logic (tables, schemas, deterministic conditions). Brittle when facing open-ended inputs.
- **Implicit (Tacit) Knowledge**: Intuitive, latent representations (face recognition, tone, semantics) that cannot be expressed as manual rules. Machine Learning's primary breakthrough is learning implicit representations directly from data.

### 3. Historical Eras & The Deep Learning Renaissance
- **Era 1: Rule-Based Systems (1950s–1980s)**: Expert systems hit combinatorial explosion and context blindness.
- **The AI Winters**: Overpromising followed by severe compute/data bottlenecks.
- **The 2012 Deep Learning Breakthrough**: Convergence of **Big Data** (web scale) + **Massive Compute** (NVIDIA GPUs / CUDA) + **Deep Neural Architectures** (AlexNet).

### 4. The Challenge of Natural Language Processing (NLP)
- Why human language is computationally hard: Polysemy, syntactic ambiguity, idioms, coreference resolution.
- **Dense Word Embeddings (Word2Vec / GloVe)**: Mapping discrete vocabulary words to high-dimensional continuous geometric spaces where distance reflects semantic affinity:
  $$\text{Vector}(\text{"King"}) - \text{Vector}(\text{"Man"}) + \text{Vector}(\text{"Woman"}) \approx \text{Vector}(\text{"Queen"})$$
- **The Sequential Bottleneck of RNNs/LSTMs**:
  - Catastrophic forgetting of long-range dependencies due to fixed hidden state size.
  - Inability to parallelize on GPU clusters due to step-by-step sequential dependencies ($t-1 \to t$).

### 5. The Transformer Revolution & Self-Attention
- **Vaswani et al. (2017)**: *"Attention Is All You Need"* discarded recurrence in favor of global pairwise Attention.
- **Self-Attention Mechanism**:
  $$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$
- Every token computes its relevance against every other token simultaneously, capturing dynamic context and resolving pronouns effortlessly.

### 6. Autoregressive LLMs & Next-Token Prediction
- Scaling laws: Massive parameters + Trillions of high-quality tokens + Compute FLOPS.
- **Why Next-Token Prediction creates emergent intelligence**: Predicting the next word across human knowledge forces the network to internally model grammar, factual logic, mathematics, code syntax, and causal reasoning.

### 7. Frontier Horizons (2024 - 2026+)
- **Native Multimodality**: Shared token representations across text, vision, audio, and code.
- **Test-Time Compute & Deliberative Reasoning**: Chain-of-Thought, search trees, and verifier-guided reinforcement learning.
- **Autonomous Multi-Agent Systems**: Tool use, execution harnesses, and persistent memory.

---

*Curated by [Pankaj Kumar](https://github.com/Pankaj2512) | AI & Automation Engineer at State Street*
