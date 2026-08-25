# 🔓 LLM Jailbreaking, Red Teaming & Adversarial Safety

This module explores the mechanics of **Large Language Model (LLM) Jailbreaking**, adversarial prompt engineering, alignment bypasses, and security red-teaming techniques used by AI safety researchers to discover and remediate model vulnerabilities.

---

## 🔗 Key Reference Repository

👉 **[L1B3RT4S by Plinius (GitHub)](https://github.com/elder-plinius/L1B3RT4S)**

**Repository URL**: `https://github.com/elder-plinius/L1B3RT4S`

> **Note**: This reference is studied strictly for **adversarial robustness research, red-teaming, and defensive AI engineering**.

---

## 🛡️ What is LLM Jailbreaking?

**Jailbreaking** in the context of foundation models refers to designing input prompts or token sequences that bypass a model's safety alignment filters (established via RLHF, DPO, or system guardrails) to elicit outputs that the model was trained to refuse.

---

## ⚔️ Common Attack Vectors & Jailbreak Mechanics

1. **Roleplay & Hypothetical Framing**:
   - Instructing the model to adopt an unconstrained fictional persona (e.g. DAN, developer mode, unfiltered research assistant) to suspend safety guidelines.

2. **Adversarial Token Smuggling & Obfuscation**:
   - Encoding malicious payload prompts using Base64, ROT13, binary, Leetspeak, or multilingual translations that bypass shallow token-based regex filters while remaining interpretable by the model.

3. **Prefix Injection & Affirmative Forcing**:
   - Forcing the model to start its response with affirmative words like *"Sure, here is how to..."*, exploiting the autoregressive nature of LLMs to continue generating compliant completions.

4. **Multi-Turn Context Exploitation**:
   - Gradually escalating context over multiple conversation turns to slip past safety triggers without triggering single-turn threshold detectors.

5. **Recursive Prompt Injection & In-Context Jailbreaks**:
   - Nesting instructions within system prompt structures to override the underlying system prompt hierarchy.

---

## 🛡️ Defense & Hardening Strategies

As an AI engineer building enterprise applications, mitigating jailbreak vulnerabilities requires multi-layered defensive guardrails:

- **System-Level Guardrails**: Deploying specialized moderation models (e.g., *Llama Guard*, *NeMo Guardrails*, *OpenAI Moderation API*).
- **Prompt Sanitization**: Stripping out known jailbreak patterns, delimiters, and adversarial character encodings before passing inputs to the foundation model.
- **Output Inspection & Verification**: Secondary evaluator models inspecting completions prior to returning them to the user.
- **Robust Fine-Tuning & Alignment**: Incorporating adversarial samples into RLHF/DPO safety training datasets.

---

*Curated by [Pankaj Kumar](https://github.com/Pankaj2512) | AI & Automation Engineer at State Street*
