import os
import sys

class PDFBuilder:
    def __init__(self, width=1920, height=1080):
        self.width = width
        self.height = height
        self.pages = []
        
    def add_page(self, stream_ops):
        self.pages.append("\n".join(stream_ops))
        
    def build(self, filename):
        objects = []
        objects.append("<< /Type /Catalog /Pages 2 0 R >>")
        objects.append(None)
        objects.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
        objects.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")
        objects.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Oblique >>")
        
        page_obj_ids = []
        content_obj_ids = []
        curr_obj = 6
        for i, page_stream in enumerate(self.pages):
            p_id = curr_obj
            c_id = curr_obj + 1
            curr_obj += 2
            page_obj_ids.append(p_id)
            content_obj_ids.append(c_id)
            
            page_obj = f"""<<
  /Type /Page
  /Parent 2 0 R
  /MediaBox [0 0 {self.width} {self.height}]
  /Contents {c_id} 0 R
  /Resources <<
    /Font <<
      /F1 3 0 R
      /F2 4 0 R
      /F3 5 0 R
    >>
  >>
>>"""
            objects.append(page_obj)
            stream_bytes = page_stream.encode('latin1')
            content_obj = f"""<<
  /Length {len(stream_bytes)}
>>
stream
{page_stream}
endstream"""
            objects.append(content_obj)
            
        kids_str = " ".join([f"{pid} 0 R" for pid in page_obj_ids])
        objects[1] = f"""<<
  /Type /Pages
  /Kids [{kids_str}]
  /Count {len(page_obj_ids)}
>>"""
        
        with open(filename, 'wb') as f:
            f.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
            offsets = []
            for i, obj in enumerate(objects):
                offsets.append(f.tell())
                obj_str = f"{i+1} 0 obj\n{obj}\nendobj\n"
                f.write(obj_str.encode('latin1'))
                
            xref_offset = f.tell()
            f.write(f"xref\n0 {len(objects)+1}\n".encode('latin1'))
            f.write(b"0000000000 65535 f \n")
            for off in offsets:
                f.write(f"{off:010d} 00000 n \n".encode('latin1'))
                
            f.write(f"trailer\n<<\n  /Size {len(objects)+1}\n  /Root 1 0 R\n>>\nstartxref\n{xref_offset}\n%%EOF\n".encode('latin1'))
            print(f"Generated {filename} successfully ({len(self.pages)} slides).")

def esc(text):
    return text.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')

def bullet(cx, cy, r=5.5, color="1 1 1"):
    k = 0.55228475 * r
    return f"""{color} rg
{cx+r:.2f} {cy:.2f} m
{cx+r:.2f} {cy+k:.2f} {cx+k:.2f} {cy+r:.2f} {cx:.2f} {cy+r:.2f} c
{cx-k:.2f} {cy+r:.2f} {cx-r:.2f} {cy+k:.2f} {cx-r:.2f} {cy:.2f} c
{cx-r:.2f} {cy-k:.2f} {cx-k:.2f} {cy-r:.2f} {cx:.2f} {cy-r:.2f} c
{cx+k:.2f} {cy-r:.2f} {cx+r:.2f} {cy-k:.2f} {cx+r:.2f} {cy:.2f} c
f"""

def card(x, y, w, h, bg_color="0.08 0.08 0.1", border_color="0.2 0.22 0.28", line_width=1.5):
    return f"""{bg_color} rg
{x} {y} {w} {h} re f
{border_color} RG
{line_width} w
{x} {y} {w} {h} re S"""

def text_cmd(font, size, x, y, string_val, color="1 1 1"):
    escaped = esc(string_val)
    return f"""{color} rg
BT
{font} {size} Tf
{x} {y} Td
({escaped}) Tj
ET"""

def wrap_text(text, max_chars):
    words = text.split()
    lines = []
    curr = []
    curr_len = 0
    for w in words:
        if curr_len + len(w) + (1 if curr else 0) <= max_chars:
            curr.append(w)
            curr_len += len(w) + (1 if len(curr) > 1 else 0)
        else:
            if curr:
                lines.append(" ".join(curr))
            curr = [w]
            curr_len = len(w)
    if curr:
        lines.append(" ".join(curr))
    return lines

def main():
    b = PDFBuilder(1920, 1080)
    bg = "0 0 0 rg\n0 0 1920 1080 re\nf"

    # ==================== SLIDE 1: Title ====================
    s1 = [
        bg,
        "0.22 0.58 0.98 rg\n160 670 120 8 re\nf",
        text_cmd("/F2", 80, 160, 550, "Neural Networks from Scratch", "1 1 1"),
        text_cmd("/F1", 36, 160, 460, "Mathematical Foundations, Activations, Backpropagation & Optimizers", "0.65 0.7 0.78"),
        text_cmd("/F2", 28, 160, 160, "Pankaj Kumar", "1 1 1"),
        text_cmd("/F1", 24, 160, 120, "AI & Automation Engineer | State Street   -   github.com/Pankaj2512/AI-ML", "0.55 0.6 0.7")
    ]
    b.add_page(s1)

    # ==================== SLIDE 2: From Rules to Patterns ====================
    s2 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "From Deterministic Rules to Learned Patterns", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Why classical programming logic fails at high dimensionality and how machine learning solves it.", "0.6 0.65 0.75"),
        
        card(160, 180, 780, 560, bg_color="0.07 0.08 0.1", border_color="0.3 0.22 0.28", line_width=1.5),
        text_cmd("/F2", 34, 205, 680, "Traditional Software Logic", "1 0.45 0.45"),
        text_cmd("/F3", 22, 205, 640, "Input Data + Hardcoded Rules --> Output Answers", "0.6 0.65 0.75"),
    ]
    trad_bullets = [
        "Humans must manually anticipate every possible state.",
        "Deterministic conditional trees (if/else, switch case).",
        "Breaks completely when facing ambiguous sensory inputs.",
        "Example: Manually writing rules to classify handwritten digits."
    ]
    y = 560
    for item in trad_bullets:
        s2.append(bullet(205, y + 8, r=5.0, color="1 0.45 0.45"))
        lines = wrap_text(item, 42)
        ty = y
        for l in lines:
            s2.append(text_cmd("/F1", 22, 230, ty, l, "0.85 0.88 0.94"))
            ty -= 32
        y -= 85

    s2.extend([
        card(980, 180, 780, 560, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 34, 1025, 680, "Machine Learning Paradigm", "0.35 0.75 1"),
        text_cmd("/F3", 22, 1025, 640, "Input Data + Output Answers --> Learned Model Rules", "0.6 0.65 0.75"),
    ])
    ml_bullets = [
        "Algorithm automatically discovers patterns from data.",
        "Learns a parameterized continuous function f(x; theta).",
        "Generalizes gracefully across novel, unseen test samples.",
        "Enables solutions for vision, language, speech, and reasoning."
    ]
    y = 560
    for item in ml_bullets:
        s2.append(bullet(1025, y + 8, r=5.0, color="0.35 0.75 1"))
        lines = wrap_text(item, 42)
        ty = y
        for l in lines:
            s2.append(text_cmd("/F1", 22, 1050, ty, l, "0.85 0.88 0.94"))
            ty -= 32
        y -= 85
    b.add_page(s2)

    # ==================== SLIDE 3: The Simplest Estimator ====================
    s3 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The Simplest Estimator: Linear Fitting", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Before multi-layer networks, consider finding the relationship y = wx + b automatically.", "0.6 0.65 0.75"),
        
        card(160, 480, 1600, 260, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 30, 205, 680, "Linear Regression as a 1-Neuron System:", "0.35 0.75 1"),
        text_cmd("/F1", 26, 205, 620, "Given house size (sq ft) x and price y:  Price ~= (w * Size) + b", "0.92 0.95 1"),
        text_cmd("/F1", 22, 205, 565, "Example: Size 1,000 sq ft -> $200,000  |  Size 2,000 sq ft -> $400,000  |  Size 2,500 sq ft -> ?", "0.75 0.8 0.88"),
        text_cmd("/F1", 22, 205, 520, "Optimal parameters found by algorithm: w = 200 ($/sq ft), b = 0  -->  Predicted: $500,000", "0.35 0.85 0.45"),

        card(160, 180, 1600, 260, bg_color="0.08 0.09 0.12", border_color="0.35 0.25 0.45", line_width=1.5),
        text_cmd("/F2", 28, 205, 380, "Core Question of Machine Learning:", "0.85 0.45 1"),
        text_cmd("/F1", 24, 205, 320, "How does a computer discover the optimal weight w and bias b automatically without human intervention?", "0.92 0.95 1"),
        text_cmd("/F1", 22, 205, 260, "Answer: Start with random guesses -> calculate error -> step downhill against the loss gradient.", "0.75 0.8 0.88"),
        text_cmd("/F1", 22, 205, 215, "Neural networks generalize this principle across millions of non-linear parameters.", "0.7 0.75 0.85")
    ]
    b.add_page(s3)

    # ==================== SLIDE 4: Anatomy of Artificial Neuron ====================
    s4 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Anatomy of the Artificial Neuron (Perceptron)", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "The atomic building block of all deep neural networks is an affine transformation followed by non-linearity.", "0.6 0.65 0.75"),
        
        card(160, 580, 1600, 180, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5", line_width=2),
        text_cmd("/F2", 36, 205, 690, "Neuron Output Equation:   y_hat = sigma( w^T x + b ) = sigma( SUM(w_i * x_i) + b )", "0.35 0.75 1"),
        text_cmd("/F1", 22, 205, 630, "Where x is input vector, w is weight vector, b is bias scalar, and sigma is non-linear activation.", "0.75 0.8 0.88"),
    ]
    components = [
        ("1. Inputs (x_i)", "Numerical feature representations (e.g. pixel intensities, token embeddings, tabular features)."),
        ("2. Weights (w_i)", "Learnable parameters representing the relative importance/affinity of each incoming signal."),
        ("3. Bias (b)", "Learnable offset scalar that shifts the activation threshold independently of inputs."),
        ("4. Activation (sigma)", "Non-linear function that squashes or shapes the linear pre-activation sum z.")
    ]
    y = 440
    for title, desc in components:
        s4.append(card(160, y - 10, 1600, 85, bg_color="0.07 0.08 0.1", border_color="0.2 0.22 0.28"))
        s4.append(text_cmd("/F2", 26, 200, y + 35, title, "0.35 0.75 1"))
        s4.append(text_cmd("/F1", 23, 560, y + 35, desc, "0.85 0.88 0.92"))
        y -= 105
    b.add_page(s4)

    # ==================== SLIDE 5: The Linearity Collapse Problem ====================
    s5 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The Linearity Collapse Problem", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Why stacking multiple linear layers without activation functions provides zero additional power.", "0.6 0.65 0.75"),
        
        card(160, 440, 1600, 300, bg_color="0.08 0.07 0.08", border_color="0.5 0.25 0.25", line_width=1.5),
        text_cmd("/F2", 30, 205, 680, "Mathematical Proof of Linear Collapse:", "1 0.45 0.45"),
        text_cmd("/F1", 24, 205, 620, "Layer 1:   h = W_1 x + b_1", "0.92 0.95 1"),
        text_cmd("/F1", 24, 205, 570, "Layer 2:   y = W_2 h + b_2  =  W_2(W_1 x + b_1) + b_2", "0.92 0.95 1"),
        text_cmd("/F1", 24, 205, 520, "Expanded:  y = (W_2 W_1) x + (W_2 b_1 + b_2)", "0.92 0.95 1"),
        text_cmd("/F1", 24, 205, 470, "Simplified: y = W' x + b'   (where W' = W_2 W_1,  b' = W_2 b_1 + b_2)", "0.35 0.85 0.45"),

        card(160, 160, 1600, 240, bg_color="0.08 0.09 0.12", border_color="0.35 0.25 0.45", line_width=1.5),
        text_cmd("/F2", 28, 205, 340, "Core Takeaway:", "0.85 0.45 1"),
        text_cmd("/F1", 24, 205, 280, "A neural network with 100 consecutive linear layers is mathematically identical to a single 1-layer matrix.", "0.92 0.95 1"),
        text_cmd("/F1", 22, 205, 225, "Non-linear activation functions are strictly required to create curved, complex decision boundaries.", "0.75 0.8 0.88")
    ]
    b.add_page(s5)

    # ==================== SLIDE 6: Universal Approximation & Non-Linearity ====================
    s6 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Universal Approximation Theorem", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "How non-linear activations unlock the ability to model any continuous mathematical function.", "0.6 0.65 0.75"),
        
        card(160, 500, 1600, 240, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5", line_width=2),
        text_cmd("/F2", 32, 205, 680, "The Universal Approximation Theorem (Cybenko, 1989; Hornik, 1991):", "0.35 0.75 1"),
        text_cmd("/F1", 24, 205, 615, "A feedforward network with at least one non-linear hidden layer and sufficient neurons can", "0.92 0.95 1"),
        text_cmd("/F1", 24, 205, 565, "approximate any continuous function on compact subsets of R^n to arbitrary precision epsilon > 0.", "0.92 0.95 1"),

        card(160, 180, 500, 280, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5"),
        text_cmd("/F2", 26, 190, 400, "1. Bending Space", "0.35 0.75 1"),
        text_cmd("/F1", 21, 190, 335, "Activations wrap and fold", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 190, 295, "coordinate space to separate", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 190, 255, "non-linearly separable data.", "0.8 0.85 0.9"),

        card(710, 180, 500, 280, bg_color="0.07 0.08 0.1", border_color="0.35 0.45 0.6"),
        text_cmd("/F2", 26, 740, 400, "2. Compositional Depth", "0.4 0.85 1"),
        text_cmd("/F1", 21, 740, 335, "Deep layers learn hierarchies", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 740, 295, "of features (edges -> parts ->", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 740, 255, "objects -> semantic concepts).", "0.8 0.85 0.9"),

        card(1260, 180, 500, 280, bg_color="0.07 0.08 0.1", border_color="0.45 0.3 0.65"),
        text_cmd("/F2", 26, 1290, 400, "3. Gradient Flow", "0.85 0.45 1"),
        text_cmd("/F1", 21, 1290, 335, "Proper activations allow", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 1290, 295, "error gradients to flow back", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 1290, 255, "without dying or exploding.", "0.8 0.85 0.9"),
    ]
    b.add_page(s6)

    # ==================== SLIDE 7: Activation Functions Menu ====================
    s7 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The Activation Function Spectrum", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Comparing classic functions against modern LLM architectural standards.", "0.6 0.65 0.75"),
        
        card(160, 460, 780, 280, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 28, 200, 685, "Sigmoid & Tanh (Classic)", "0.35 0.75 1"),
        text_cmd("/F1", 22, 200, 630, "Sigmoid: sigma(z) = 1 / (1 + e^-z)   [Outputs range (0, 1)]", "0.9 0.92 0.96"),
        text_cmd("/F1", 22, 200, 580, "Tanh:    tanh(z) = (e^z - e^-z) / (e^z + e^-z)   [Range (-1, 1)]", "0.9 0.92 0.96"),
        text_cmd("/F1", 20, 200, 520, "Limitation: Vanishing gradients when saturated (|z| >> 0).", "1 0.45 0.45"),

        card(980, 460, 780, 280, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 28, 1020, 685, "ReLU (Deep Learning Breakthrough)", "0.4 0.85 1"),
        text_cmd("/F1", 22, 1020, 630, "Formula: ReLU(z) = max(0, z)", "0.9 0.92 0.96"),
        text_cmd("/F1", 22, 1020, 580, "Derivative is exactly 1 for all z > 0 (prevents gradient decay).", "0.9 0.92 0.96"),
        text_cmd("/F1", 20, 1020, 520, "Enabled training of 50-100+ layer networks in vision and speech.", "0.35 0.85 0.45"),

        card(160, 160, 1600, 260, bg_color="0.08 0.09 0.12", border_color="0.45 0.3 0.65", line_width=1.5),
        text_cmd("/F2", 28, 200, 365, "Modern LLM Activations: GELU & SwiGLU", "0.85 0.45 1"),
        text_cmd("/F1", 23, 200, 310, "GELU (Gaussian Error Linear Unit): Smooth non-zero gradient for negative values, used in BERT & GPT.", "0.92 0.95 1"),
        text_cmd("/F1", 23, 200, 260, "SwiGLU (Swish Gated Linear Unit): Gated product activation used in LLaMA, Mistral, and Claude.", "0.92 0.95 1"),
        text_cmd("/F1", 20, 200, 210, "Provides smoother loss landscapes and faster convergence during trillion-token pre-training.", "0.75 0.8 0.88")
    ]
    b.add_page(s7)

    # ==================== SLIDE 8: Loss Functions ====================
    s8 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Quantifying Error: Objective Loss Functions", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "The loss function L(theta) maps high-dimensional model error into a single scalar value to minimize.", "0.6 0.65 0.75"),
        
        card(160, 460, 780, 280, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 28, 200, 685, "Mean Squared Error (MSE)", "0.35 0.75 1"),
        text_cmd("/F1", 22, 200, 625, "L_MSE = (1/N) * SUM( (y_i - y_hat_i)^2 )", "0.9 0.92 0.96"),
        text_cmd("/F1", 21, 200, 565, "- Used for continuous regression problems.", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 200, 520, "- Penalizes large outliers quadratically.", "0.8 0.85 0.9"),

        card(980, 460, 780, 280, bg_color="0.07 0.08 0.1", border_color="0.45 0.3 0.65", line_width=1.5),
        text_cmd("/F2", 28, 1020, 685, "Cross-Entropy Loss (Log Loss)", "0.85 0.45 1"),
        text_cmd("/F1", 22, 1020, 625, "L_CE = - (1/N) * SUM( y_i * log(p_i) )", "0.9 0.92 0.96"),
        text_cmd("/F1", 21, 1020, 565, "- Standard for classification & language modeling.", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 1020, 520, "- Maximizes log probability of the correct class.", "0.8 0.85 0.9"),

        card(160, 160, 1600, 260, bg_color="0.06 0.07 0.09", border_color="0.22 0.28 0.38", line_width=1.5),
        text_cmd("/F2", 26, 200, 365, "Key Principle:", "0.4 0.85 1"),
        text_cmd("/F1", 23, 200, 305, "The gradient of the loss with respect to parameters, grad_theta L, points directly uphill.", "0.92 0.95 1"),
        text_cmd("/F1", 23, 200, 255, "By taking negative steps (- grad_theta L), the network navigates downhill towards optimal parameters.", "0.92 0.95 1"),
        text_cmd("/F1", 20, 200, 205, "This forms the foundational mathematical engine of all modern deep learning.", "0.7 0.75 0.85")
    ]
    b.add_page(s8)

    # ==================== SLIDE 9: Backpropagation & Chain Rule ====================
    s9 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Backpropagation: Credit Assignment via Chain Rule", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "How error signals propagate backward to calculate exact partial derivatives for every weight.", "0.6 0.65 0.75"),
        
        card(160, 500, 1600, 240, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5", line_width=2),
        text_cmd("/F2", 32, 205, 680, "The Chain Rule of Calculus:", "0.35 0.75 1"),
        text_cmd("/F1", 26, 205, 615, "d(Loss) / d(w_i)  =  (d(Loss) / d(a))  *  (d(a) / d(z))  *  (d(z) / d(w_i))", "0.92 0.95 1"),
        text_cmd("/F1", 22, 205, 555, "Where z = w^T x + b, a = sigma(z), and Loss is the scalar objective error.", "0.75 0.8 0.88"),
    ]
    steps_bp = [
        ("1. Output Error Signal", "Compute delta_L = d(Loss) / d(z_L) directly at the output layer."),
        ("2. Backward Layer Recursion", "Pass error signals backward through weight matrices: delta_l = (W_{l+1}^T delta_{l+1}) * sigma'(z_l)."),
        ("3. Exact Weight Gradients", "Compute gradient for every parameter in O(N) linear time: d(Loss) / d(W_l) = delta_l * a_{l-1}^T.")
    ]
    y = 380
    for title, desc in steps_bp:
        s9.append(card(160, y - 10, 1600, 85, bg_color="0.07 0.08 0.1", border_color="0.2 0.22 0.28"))
        s9.append(text_cmd("/F2", 26, 200, y + 35, title, "0.4 0.85 1"))
        s9.append(text_cmd("/F1", 23, 620, y + 35, desc, "0.85 0.88 0.92"))
        y -= 105
    b.add_page(s9)

    # ==================== SLIDE 10: Gradient Descent & Learning Rates ====================
    s10 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Gradient Descent & Learning Rate Dynamics", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Weight Update Rule: W_{t+1} = W_t - eta * grad_W L  (where eta is the learning rate).", "0.6 0.65 0.75"),
        
        card(160, 200, 500, 540, bg_color="0.07 0.08 0.1", border_color="0.3 0.22 0.28"),
        text_cmd("/F2", 28, 195, 685, "Learning Rate Too Low", "1 0.45 0.45"),
        text_cmd("/F1", 22, 195, 620, "eta = 0.00001", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 195, 550, "- Tiny updates.", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 195, 495, "- Extremely slow convergence.", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 195, 440, "- Gets permanently trapped", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 195, 395, "  in poor local minima.", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 195, 340, "- Wastes compute cycles.", "0.85 0.88 0.94"),

        card(710, 200, 500, 540, bg_color="0.07 0.08 0.1", border_color="0.25 0.45 0.3"),
        text_cmd("/F2", 28, 745, 685, "Optimal Learning Rate", "0.35 0.85 0.45"),
        text_cmd("/F1", 22, 745, 620, "eta = 0.001 (with warmup)", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 745, 550, "- Swift, steady descent.", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 745, 495, "- Smoothly settles into low", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 745, 450, "  error valleys.", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 745, 395, "- Optimal generalization", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 745, 350, "  on validation data.", "0.85 0.88 0.94"),

        card(1260, 200, 500, 540, bg_color="0.07 0.08 0.1", border_color="0.35 0.22 0.28"),
        text_cmd("/F2", 28, 1295, 685, "Learning Rate Too High", "1 0.45 0.45"),
        text_cmd("/F1", 22, 1295, 620, "eta = 1.0", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 1295, 550, "- Overshoots minima.", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 1295, 495, "- Wild loss oscillations.", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 1295, 440, "- Exploding gradients", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 1295, 395, "  resulting in NaN loss.", "0.85 0.88 0.94"),
        text_cmd("/F1", 22, 1295, 340, "- Training completely fails.", "0.85 0.88 0.94"),
    ]
    b.add_page(s10)

    # ==================== SLIDE 11: Advanced Optimizers ====================
    s11 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Modern Optimizers: From SGD to AdamW", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "How adaptive learning rate algorithms accelerate deep neural network training.", "0.6 0.65 0.75"),
        
        card(160, 480, 780, 260, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 28, 200, 685, "SGD with Momentum", "0.35 0.75 1"),
        text_cmd("/F1", 22, 200, 625, "v_t = beta * v_{t-1} + (1 - beta) * grad_L", "0.9 0.92 0.96"),
        text_cmd("/F1", 21, 200, 565, "- Accumulates velocity in consistent gradient directions.", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 200, 520, "- Dampens high-frequency oscillations across ravines.", "0.8 0.85 0.9"),

        card(980, 480, 780, 260, bg_color="0.07 0.08 0.1", border_color="0.45 0.3 0.65", line_width=1.5),
        text_cmd("/F2", 28, 1020, 685, "Adam (Adaptive Moment Estimation)", "0.85 0.45 1"),
        text_cmd("/F1", 22, 1020, 625, "Tracks 1st moment (mean) and 2nd moment (uncentered variance).", "0.9 0.92 0.96"),
        text_cmd("/F1", 21, 1020, 565, "- Automatically scales learning rate for each parameter.", "0.8 0.85 0.9"),
        text_cmd("/F1", 21, 1020, 520, "- Fast convergence on sparse features.", "0.8 0.85 0.9"),

        card(160, 160, 1600, 280, bg_color="0.06 0.07 0.09", border_color="0.22 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 28, 200, 385, "AdamW: The Gold Standard for LLMs & Vision Transformers", "0.4 0.85 1"),
        text_cmd("/F1", 23, 200, 325, "Loshchilov & Hutter (2019) proved that original Adam blended L2 regularization into adaptive gradients incorrectly.", "0.92 0.95 1"),
        text_cmd("/F1", 23, 200, 275, "AdamW decouples weight decay directly from gradient updates: theta_{t+1} = theta_t - eta * m_hat / (sqrt(v_hat) + eps) - eta * lambda * theta_t.", "0.35 0.85 0.45"),
        text_cmd("/F1", 21, 200, 220, "Virtually all modern foundation models (LLaMA, GPT-4, Mistral) are trained with AdamW.", "0.75 0.8 0.88")
    ]
    b.add_page(s11)

    # ==================== SLIDE 12: The Full Training Loop ====================
    s12 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The PyTorch Training Loop Lifecycle", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "The standard 5-step iteration executed across every epoch of deep learning.", "0.6 0.65 0.75"),
        
        card(160, 160, 1600, 580, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5", line_width=1.5),
    ]
    loop_steps = [
        ("Step 1: Forward Pass", "y_pred = model(x_batch)", "Pass inputs through all layers to compute predictions."),
        ("Step 2: Loss Evaluation", "loss = criterion(y_pred, y_true)", "Measure prediction error against target labels."),
        ("Step 3: Gradient Zeroing", "optimizer.zero_grad()", "Clear accumulated gradients from prior iterations."),
        ("Step 4: Backward Pass", "loss.backward()", "Autograd computes d(Loss)/d(W) for all parameters."),
        ("Step 5: Parameter Step", "optimizer.step()", "Update weights using calculated gradient updates.")
    ]
    y = 660
    for title, code, desc in loop_steps:
        s12.append(text_cmd("/F2", 25, 200, y, title, "0.35 0.75 1"))
        s12.append(text_cmd("/F1", 22, 600, y, code, "0.35 0.85 0.45"))
        s12.append(text_cmd("/F1", 21, 1050, y, desc, "0.8 0.85 0.9"))
        s12.append("0.18 0.22 0.3 RG\n1 w\n200 " + str(y - 18) + " m 1720 " + str(y - 18) + " l S")
        y -= 95
    b.add_page(s12)

    # ==================== SLIDE 13: Scaling: XOR to 1 Trillion Parameters ====================
    s13 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The Scaling Continuum: From XOR to Frontier LLMs", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "The exact same fundamental training loop operates across all scales.", "0.6 0.65 0.75"),
        
        card(160, 200, 500, 540, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5"),
        text_cmd("/F2", 28, 195, 680, "2-Layer XOR Network", "0.35 0.75 1"),
        text_cmd("/F2", 34, 195, 620, "~20 Parameters", "0.92 0.95 1"),
        text_cmd("/F1", 21, 195, 550, "- 2 input features.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 195, 505, "- 1 hidden layer (4 nodes).", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 195, 460, "- 1 output node.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 195, 405, "- Solves non-linear XOR.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 195, 350, "- Runs in 0.01 sec on CPU.", "0.85 0.88 0.94"),

        card(710, 200, 500, 540, bg_color="0.07 0.08 0.1", border_color="0.35 0.45 0.6"),
        text_cmd("/F2", 28, 745, 680, "ResNet-50 (Vision)", "0.4 0.85 1"),
        text_cmd("/F2", 34, 745, 620, "~25 Million Parameters", "0.92 0.95 1"),
        text_cmd("/F1", 21, 745, 550, "- 50 convolutional layers.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 745, 505, "- Residual skip connections.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 745, 460, "- Classifies 1,000 objects.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 745, 405, "- ImageNet superhuman vision.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 745, 350, "- Trains on 8 GPUs.", "0.85 0.88 0.94"),

        card(1260, 200, 500, 540, bg_color="0.07 0.08 0.1", border_color="0.45 0.3 0.65"),
        text_cmd("/F2", 28, 1295, 680, "GPT-4 / LLaMA 3.1 405B", "0.85 0.45 1"),
        text_cmd("/F2", 34, 1295, 620, "~400B - 1.8 Trillion", "0.92 0.95 1"),
        text_cmd("/F1", 21, 1295, 550, "- 128+ Transformer layers.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 1295, 505, "- Multi-Head Attention.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 1295, 460, "- Emergent reasoning & code.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 1295, 405, "- 15 Trillion tokens.", "0.85 0.88 0.94"),
        text_cmd("/F1", 21, 1295, 350, "- Trains on 16,000+ GPUs.", "0.85 0.88 0.94"),
    ]
    b.add_page(s13)

    # ==================== SLIDE 14: Summary & Key Takeaways ====================
    s14 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Key Takeaways: The 4 Pillars of Deep Learning", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "A concise synthesis of everything required to understand and build neural systems.", "0.6 0.65 0.75")
    ]
    pillars = [
        ("1. Architecture (Representation)", "Stacking affine transformations with non-linear activation functions (ReLU, GELU, SwiGLU) creates high-dimensional function approximators.", 160, 480),
        ("2. Objective Loss (Feedback)", "Loss functions (MSE, Cross-Entropy) map prediction errors into a single scalar value that guides the learning trajectory downhill.", 980, 480),
        ("3. Backpropagation (Credit)", "The chain rule allows exact partial derivatives d(Loss)/d(W) to be calculated across all layers in linear O(N) computational time.", 160, 180),
        ("4. Optimization (Descent)", "Optimizers (AdamW, SGD) step parameters downhill against the loss gradient to achieve minimal error and high generalization.", 980, 180),
    ]
    for title, desc, cx, cy in pillars:
        s14.append(card(cx, cy, 780, 260, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5", line_width=1.5))
        s14.append(text_cmd("/F2", 28, cx + 35, cy + 195, title, "0.35 0.75 1"))
        lines = wrap_text(desc, 42)
        ty = cy + 140
        for l in lines:
            s14.append(text_cmd("/F1", 22, cx + 35, ty, l, "0.85 0.88 0.94"))
            ty -= 34
    b.add_page(s14)

    # ==================== SLIDE 15: Questions & Next Class ====================
    s15 = [
        bg,
        text_cmd("/F2", 82, 160, 560, "Questions & Discussion", "1 1 1"),
        text_cmd("/F1", 34, 160, 480, "Next Module: 03_Transformer - Self-Attention, Multi-Head Attention & KV Cache", "0.4 0.8 1"),
        text_cmd("/F1", 26, 160, 200, "github.com/Pankaj2512/AI-ML   |   Curated by Pankaj Kumar", "0.6 0.65 0.7")
    ]
    b.add_page(s15)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_pdf = os.path.join(script_dir, "Neural_Networks_From_Scratch.pdf")
    b.build(out_pdf)

if __name__ == "__main__":
    main()
