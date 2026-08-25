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
        text_cmd("/F2", 84, 160, 550, "Foundations of Modern AI", "1 1 1"),
        text_cmd("/F1", 36, 160, 460, "From Core Principles & Vector Spaces to Transformers and LLMs", "0.65 0.7 0.78"),
        text_cmd("/F2", 28, 160, 160, "Pankaj Kumar", "1 1 1"),
        text_cmd("/F1", 24, 160, 120, "AI & Automation Engineer | State Street   -   github.com/Pankaj2512/AI-ML", "0.55 0.6 0.7")
    ]
    b.add_page(s1)

    # ==================== SLIDE 2: Deconstructing Intelligence ====================
    s2 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Deconstructing Intelligence", "1 1 1"),
        card(160, 580, 1600, 220, bg_color="0.06 0.07 0.09", border_color="0.22 0.3 0.45", line_width=2),
        text_cmd("/F2", 32, 200, 735, "Working Definition of Machine Intelligence:", "0.3 0.75 1"),
        text_cmd("/F1", 26, 200, 680, "The capacity of an autonomous computational system to perceive context, generalize from", "0.92 0.94 0.98"),
        text_cmd("/F1", 26, 200, 635, "experience, and execute goal-directed actions across high-dimensional, uncertain domains.", "0.92 0.94 0.98"),
    ]
    traits = [
        ("Contextual Perception", "Extracting meaningful latent signals from unstructured raw sensory data."),
        ("Generalization", "Transferring learned representations to unseen test distributions without failing."),
        ("Goal-Directed Adaptation", "Optimizing decision pathways iteratively through internal loss feedback.")
    ]
    y = 480
    for title, desc in traits:
        s2.append(card(160, y - 10, 1600, 85, bg_color="0.07 0.08 0.1", border_color="0.18 0.22 0.3"))
        s2.append(text_cmd("/F2", 26, 200, y + 35, title, "0.35 0.75 1"))
        s2.append(text_cmd("/F1", 24, 590, y + 35, desc, "0.85 0.88 0.92"))
        y -= 105
    b.add_page(s2)

    # ==================== SLIDE 3: The Core Mechanism of Learning ====================
    s3 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The Core Mechanism of Learning", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Learning is continuous parameter adjustment guided by objective loss feedback.", "0.6 0.65 0.75")
    ]
    steps_data = [
        ("01", "Forward Pass", "Compute predictions based on current model weights (W) and biases (b).", 160, 480),
        ("02", "Error Calculation", "Quantify divergence between prediction and ground-truth using Loss L(theta).", 980, 480),
        ("03", "Credit Assignment", "Propagate gradient signals backwards through layers via chain-rule calculus.", 160, 200),
        ("04", "Parameter Update", "Nudge parameters against the loss gradient using optimizers like AdamW.", 980, 200)
    ]
    for idx, name, desc, cx, cy in steps_data:
        s3.append(card(cx, cy, 780, 240, bg_color="0.07 0.08 0.11", border_color="0.22 0.32 0.48", line_width=1.5))
        s3.append(text_cmd("/F2", 30, cx + 40, cy + 175, idx + "  |  " + name, "0.35 0.75 1"))
        lines = wrap_text(desc, 44)
        ty = cy + 115
        for line in lines:
            s3.append(text_cmd("/F1", 24, cx + 40, ty, line, "0.85 0.88 0.94"))
            ty -= 38
    b.add_page(s3)

    # ==================== SLIDE 4: Taxonomy of Knowledge ====================
    s4 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Taxonomy of Knowledge: Explicit vs Implicit", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Understanding how different types of knowledge require fundamentally different architectures.", "0.6 0.65 0.75"),
        
        # Explicit Card
        card(160, 160, 780, 580, bg_color="0.06 0.07 0.09", border_color="0.22 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 34, 205, 680, "Explicit Knowledge", "0.35 0.75 1"),
        text_cmd("/F3", 22, 205, 640, "Declarative, symbolic, and easily codified", "0.6 0.65 0.75"),
    ]
    exp_bullets = [
        "Easily documented in tables, schemas & if-else rules.",
        "Deterministic: Fixed rules produce exact outputs.",
        "Examples: Tax calculation rules, chess piece rules.",
        "Limitation: Extremely brittle against noisy edge cases."
    ]
    y = 560
    for b_item in exp_bullets:
        s4.append(bullet(205, y + 8, r=5.0, color="0.35 0.75 1"))
        lines = wrap_text(b_item, 42)
        ty = y
        for l in lines:
            s4.append(text_cmd("/F1", 22, 230, ty, l, "0.85 0.88 0.94"))
            ty -= 32
        y -= 85

    # Implicit Card
    s4.extend([
        card(980, 160, 780, 580, bg_color="0.06 0.07 0.09", border_color="0.45 0.25 0.6", line_width=1.5),
        text_cmd("/F2", 34, 1025, 680, "Implicit (Tacit) Knowledge", "0.85 0.45 1"),
        text_cmd("/F3", 22, 1025, 640, "Intuitive, latent, and non-codifiable", "0.6 0.65 0.75"),
    ])
    imp_bullets = [
        "Knowledge humans have intuitively without strict rules.",
        "Distributed across millions of latent dimensions.",
        "Examples: Facial recognition, humor, tone analysis.",
        "Breakthrough: Deep Learning captures implicit patterns."
    ]
    y = 560
    for b_item in imp_bullets:
        s4.append(bullet(1025, y + 8, r=5.0, color="0.85 0.45 1"))
        lines = wrap_text(b_item, 42)
        ty = y
        for l in lines:
            s4.append(text_cmd("/F1", 22, 1050, ty, l, "0.85 0.88 0.94"))
            ty -= 32
        y -= 85
    b.add_page(s4)

    # ==================== SLIDE 5: Limitations of Rule-Based AI ====================
    s5 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Era 1: Why Rule-Based AI Hit a Wall", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Early AI relied on Expert Systems - hand-crafted IF-THEN heuristics designed by specialists.", "0.6 0.65 0.75")
    ]
    failures = [
        ("Combinatorial Explosion", "Real-world combinations scale exponentially. Manually writing millions of rules is impossible."),
        ("Brittle Edge Cases", "A single unexpected input or typo crashes the deterministic pipeline without fallback."),
        ("Contextual Blindness", "Language nuances (e.g. sarcasm: 'Oh great!') cannot be parsed by keyword dictionaries."),
        ("Subjective Perception", "Visual boundaries (what makes a cat a cat) cannot be formalized in deterministic rules.")
    ]
    y = 660
    for title, desc in failures:
        s5.append(card(160, y - 30, 1600, 95, bg_color="0.08 0.08 0.1", border_color="0.25 0.22 0.28"))
        s5.append(text_cmd("/F2", 26, 200, y + 25, title, "1 0.45 0.45"))
        s5.append(text_cmd("/F1", 23, 580, y + 25, desc, "0.85 0.88 0.92"))
        y -= 125
    b.add_page(s5)

    # ==================== SLIDE 6: AI Hierarchy ====================
    s6 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The Modern AI Hierarchy", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "How modern Generative AI relates to classical Machine Learning and Deep Learning.", "0.6 0.65 0.75"),
        card(160, 140, 1600, 600, bg_color="0.05 0.06 0.08", border_color="0.2 0.3 0.45", line_width=2),
        text_cmd("/F2", 26, 190, 685, "ARTIFICIAL INTELLIGENCE (Broad Goal: Machines demonstrating intelligent behavior)", "0.3 0.75 1"),
        
        card(200, 170, 1520, 480, bg_color="0.07 0.08 0.11", border_color="0.3 0.4 0.6", line_width=2),
        text_cmd("/F2", 25, 230, 600, "MACHINE LEARNING (Algorithms that learn statistical patterns directly from data)", "0.4 0.8 1"),
        
        card(240, 200, 1440, 360, bg_color="0.09 0.1 0.14", border_color="0.45 0.3 0.65", line_width=2),
        text_cmd("/F2", 24, 270, 510, "DEEP LEARNING (Multi-layer artificial neural networks extracting hierarchical features)", "0.75 0.5 1"),
        
        card(280, 230, 1360, 240, bg_color="0.12 0.13 0.18", border_color="0.85 0.45 0.95", line_width=2),
        text_cmd("/F2", 24, 310, 420, "GENERATIVE AI & LLMs (Transformers creating novel text, code, audio, and images)", "1 0.5 0.8"),
        text_cmd("/F1", 22, 310, 350, "Foundation Models (GPT-4o, Gemini 2.0, Claude 3.5, Llama 3) & Autonomous Agentic Workflows", "0.85 0.88 0.92")
    ]
    b.add_page(s6)

    # ==================== SLIDE 7: History & AI Winters ====================
    s7 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The Historical Trajectory of AI", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Three distinct eras that shaped the current state of artificial intelligence.", "0.6 0.65 0.75"),
        
        card(160, 180, 500, 560, bg_color="0.07 0.08 0.1", border_color="0.3 0.22 0.28"),
        text_cmd("/F2", 30, 195, 680, "1970s - 1990s", "1 0.45 0.45"),
        text_cmd("/F2", 26, 195, 635, "The AI Winters", "1 1 1"),
        text_cmd("/F1", 22, 195, 560, "- Overpromised capabilities.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 510, "- Severe compute bottlenecks.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 460, "- Expert systems failed scale.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 410, "- Global research funding froze.", "0.8 0.85 0.9"),

        card(710, 180, 500, 560, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5"),
        text_cmd("/F2", 30, 745, 680, "2012 Breakthrough", "0.4 0.8 1"),
        text_cmd("/F2", 26, 745, 635, "The Deep Learning Era", "1 1 1"),
        text_cmd("/F1", 22, 745, 560, "- AlexNet wins ImageNet (2012).", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 510, "- NVIDIA GPU parallelism.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 460, "- Web-scale labeled datasets.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 410, "- End-to-end backprop models.", "0.8 0.85 0.9"),

        card(1260, 180, 500, 560, bg_color="0.07 0.08 0.1", border_color="0.45 0.3 0.65"),
        text_cmd("/F2", 30, 1295, 680, "2017 - Present", "0.85 0.45 1"),
        text_cmd("/F2", 26, 1295, 635, "Transformer Revolution", "1 1 1"),
        text_cmd("/F1", 22, 1295, 560, "- Attention Is All You Need.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 510, "- Frontier Foundation Models.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 460, "- Scaling laws & emergence.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 410, "- Autonomous Agentic systems.", "0.8 0.85 0.9"),
    ]
    b.add_page(s7)

    # ==================== SLIDE 8: Why Language Is Hard ====================
    s8 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Why Language is Computationally Hard", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Computers operate on deterministic discrete math; human language is ambiguous and contextual.", "0.6 0.65 0.75")
    ]
    ambiguities = [
        ("Syntactic Ambiguity", "'I saw the astronomer with the telescope.' (Who holds the telescope?)"),
        ("Polysemy & Homonyms", "'He withdrew cash at the bank' vs 'They walked along the river bank.'"),
        ("Idiomatic & Pragmatic Depth", "'Bite the bullet' or 'Spill the beans' cannot be parsed literally word-by-word."),
        ("Coreference & Pronoun Binding", "'The trophy did not fit in the suitcase because it was too large.' (What is 'it'?)")
    ]
    y = 660
    for title, example in ambiguities:
        s8.append(card(160, y - 30, 1600, 95, bg_color="0.08 0.08 0.1", border_color="0.22 0.26 0.35"))
        s8.append(text_cmd("/F2", 26, 200, y + 25, title, "0.35 0.75 1"))
        s8.append(text_cmd("/F1", 23, 620, y + 25, example, "0.85 0.88 0.92"))
        y -= 125
    b.add_page(s8)

    # ==================== SLIDE 9: Word Embeddings ====================
    s9 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Representing Words as Dense Vectors", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Mapping discrete vocabulary tokens into high-dimensional continuous geometric space.", "0.6 0.65 0.75"),
        
        card(160, 440, 1600, 280, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 30, 205, 665, "Word Vector Representation (Embedding Dimensions)", "0.4 0.8 1"),
        text_cmd("/F1", 25, 205, 605, "Token: 'King'   -->  [ +0.89 (Royalty),  +0.92 (Masculinity),  -0.12 (Edibility), ... ]", "0.9 0.92 0.96"),
        text_cmd("/F1", 25, 205, 555, "Token: 'Queen'  -->  [ +0.88 (Royalty),  -0.90 (Masculinity),  -0.10 (Edibility), ... ]", "0.9 0.92 0.96"),
        text_cmd("/F1", 25, 205, 505, "Token: 'Apple'  -->  [ -0.95 (Royalty),   0.00 (Masculinity),  +0.96 (Edibility), ... ]", "0.9 0.92 0.96"),

        card(160, 160, 1600, 240, bg_color="0.08 0.09 0.12", border_color="0.35 0.25 0.45", line_width=1.5),
        text_cmd("/F2", 30, 205, 335, "Semantic Vector Arithmetic", "0.85 0.45 1"),
        text_cmd("/F1", 26, 205, 275, "Vector('King') - Vector('Man') + Vector('Woman')  ~=  Vector('Queen')", "0.85 0.88 0.92"),
        text_cmd("/F1", 23, 205, 220, "Geometric proximity (cosine similarity) directly reflects semantic affinity between words.", "0.7 0.75 0.8")
    ]
    b.add_page(s9)

    # ==================== SLIDE 10: RNN Limitations ====================
    s10 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Sequential Processing & The RNN Bottleneck", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Prior to Transformers, Recurrent Neural Networks (RNNs/LSTMs) processed text sequentially.", "0.6 0.65 0.75"),
        
        card(160, 460, 1600, 260, bg_color="0.08 0.07 0.08", border_color="0.5 0.25 0.25", line_width=1.5),
        text_cmd("/F2", 28, 205, 665, "Problem 1: Vanishing Gradients & Catastrophic Forgetting", "1 0.45 0.45"),
        text_cmd("/F1", 24, 205, 605, "'The author, whose books on distributed computing were translated into 40 languages, [was/were] honored.'", "0.85 0.88 0.92"),
        text_cmd("/F1", 22, 205, 545, "By compressing entire history into a single fixed vector (h_t), earlier signals degrade exponentially.", "0.7 0.75 0.8"),

        card(160, 160, 1600, 260, bg_color="0.08 0.07 0.08", border_color="0.5 0.25 0.25", line_width=1.5),
        text_cmd("/F2", 28, 205, 365, "Problem 2: Lack of Parallel Training on GPUs", "1 0.45 0.45"),
        text_cmd("/F1", 24, 205, 305, "Step t cannot begin until step t-1 completes, creating an unavoidable hardware bottleneck.", "0.85 0.88 0.92"),
        text_cmd("/F1", 22, 205, 245, "Result: Scaling models to trillions of training tokens was impossible with recurrent architectures.", "0.7 0.75 0.8")
    ]
    b.add_page(s10)

    # ==================== SLIDE 11: Transformer Paradigm ====================
    s11 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The Transformer Paradigm: Self-Attention", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Vaswani et al. (2017) discarded recurrence in favor of global pairwise Self-Attention.", "0.6 0.65 0.75"),
        
        card(160, 180, 500, 560, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 28, 195, 675, "Global Receptive Field", "0.35 0.75 1"),
        text_cmd("/F1", 22, 195, 595, "Every token attends to every", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 555, "other token simultaneously", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 515, "in O(1) path length,", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 475, "eliminating long-range", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 435, "memory loss.", "0.8 0.85 0.9"),

        card(710, 180, 500, 560, bg_color="0.06 0.07 0.09", border_color="0.35 0.45 0.6", line_width=1.5),
        text_cmd("/F2", 28, 745, 675, "Massive Parallelism", "0.4 0.85 1"),
        text_cmd("/F1", 22, 745, 595, "Whole sequence matrices", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 555, "compute concurrently via", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 515, "matrix multiplications", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 475, "(GEMM) optimized for GPU", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 435, "tensor cores.", "0.8 0.85 0.9"),

        card(1260, 180, 500, 560, bg_color="0.06 0.07 0.09", border_color="0.45 0.3 0.65", line_width=1.5),
        text_cmd("/F2", 28, 1295, 675, "Dynamic Context", "0.85 0.45 1"),
        text_cmd("/F1", 22, 1295, 595, "Token embeddings update", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 555, "dynamically based on the", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 515, "exact contextual meaning", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 475, "of surrounding words.", "0.8 0.85 0.9"),
    ]
    b.add_page(s11)

    # ==================== SLIDE 12: Attention in Action ====================
    s12 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "How Attention Resolves Context", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Demonstrating how Self-Attention dynamically disambiguates pronouns based on surrounding context.", "0.6 0.65 0.75"),
        
        card(160, 460, 1600, 260, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 28, 205, 665, "Sentence A:", "0.35 0.75 1"),
        text_cmd("/F1", 28, 205, 605, "'The animal did not cross the street because it was too tired.'", "0.92 0.94 0.98"),
        text_cmd("/F1", 23, 205, 545, "--> Attention weights dynamically link 'it' with 'animal' based on the adjective 'tired'.", "0.65 0.75 0.85"),

        card(160, 160, 1600, 260, bg_color="0.07 0.08 0.1", border_color="0.35 0.25 0.45", line_width=1.5),
        text_cmd("/F2", 28, 205, 365, "Sentence B (Single word change):", "0.85 0.45 1"),
        text_cmd("/F1", 28, 205, 305, "'The animal did not cross the street because it was too wide.'", "0.92 0.94 0.98"),
        text_cmd("/F1", 23, 205, 245, "--> Attention weights instantly re-route 'it' to 'street' based on the spatial property 'wide'.", "0.65 0.75 0.85")
    ]
    b.add_page(s12)

    # ==================== SLIDE 13: Autoregressive LLMs ====================
    s13 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "Autoregressive Large Language Models", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "How simple next-token prediction gives rise to general-purpose intelligence.", "0.6 0.65 0.75"),
        
        card(160, 360, 500, 380, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 28, 195, 675, "1. Scaled Architecture", "0.35 0.75 1"),
        text_cmd("/F1", 22, 195, 595, "Decoder-only Transformer", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 550, "stacks with billions to", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 505, "trillions of parameters.", "0.8 0.85 0.9"),

        card(710, 360, 500, 380, bg_color="0.06 0.07 0.09", border_color="0.35 0.45 0.6", line_width=1.5),
        text_cmd("/F2", 28, 745, 675, "2. Massive Pretraining", "0.4 0.85 1"),
        text_cmd("/F1", 22, 745, 595, "Trained over trillions of", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 550, "tokens of code, books,", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 505, "and high-quality web data.", "0.8 0.85 0.9"),

        card(1260, 360, 500, 380, bg_color="0.06 0.07 0.09", border_color="0.45 0.3 0.65", line_width=1.5),
        text_cmd("/F2", 28, 1295, 675, "3. Objective Function", "0.85 0.45 1"),
        text_cmd("/F1", 22, 1295, 595, "Max-likelihood next token", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 550, "prediction: P(w_t | w_<t).", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 505, "Forces deep world modeling.", "0.8 0.85 0.9"),

        card(160, 160, 1600, 160, bg_color="0.08 0.09 0.12", border_color="0.25 0.3 0.4", line_width=1.5),
        text_cmd("/F2", 24, 205, 255, "Key Insight: To accurately predict the next word across human literature, the model must", "0.92 0.95 1"),
        text_cmd("/F1", 22, 205, 210, "learn syntax, factual encyclopedic knowledge, mathematics, causal relations, and deductive logic.", "0.7 0.75 0.85")
    ]
    b.add_page(s13)

    # ==================== SLIDE 14: Frontier 2024 - 2026 ====================
    s14 = [
        bg,
        text_cmd("/F2", 76, 160, 860, "The Modern Frontier: 2024 - 2026", "1 1 1"),
        text_cmd("/F1", 30, 160, 790, "Where the cutting edge of AI engineering and research is heading right now.", "0.6 0.65 0.75"),
        
        card(160, 180, 500, 560, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5", line_width=1.5),
        text_cmd("/F2", 30, 195, 680, "Native Multimodality", "0.35 0.75 1"),
        text_cmd("/F1", 22, 195, 600, "- Unified token spaces for", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 555, "  text, vision, audio & code.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 500, "- Real-time speech-to-speech", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 455, "  and video comprehension.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 195, 400, "- Cross-modal reasoning.", "0.8 0.85 0.9"),

        card(710, 180, 500, 560, bg_color="0.06 0.07 0.09", border_color="0.35 0.45 0.6", line_width=1.5),
        text_cmd("/F2", 30, 745, 680, "Test-Time Reasoning", "0.4 0.85 1"),
        text_cmd("/F1", 22, 745, 600, "- Deliberative Chain-of-Thought", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 555, "  prior to final generation.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 500, "- Verifier-guided search", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 455, "  (MCTS, RL verification).", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 745, 400, "- Major gains in math & code.", "0.8 0.85 0.9"),

        card(1260, 180, 500, 560, bg_color="0.06 0.07 0.09", border_color="0.45 0.3 0.65", line_width=1.5),
        text_cmd("/F2", 30, 1295, 680, "Autonomous Agents", "0.85 0.45 1"),
        text_cmd("/F1", 22, 1295, 600, "- Moving from chatbots to", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 555, "  goal-directed actions.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 500, "- Tool use & orchestration.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 455, "- Persistent memory stores.", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1295, 400, "- Multi-agent team graphs.", "0.8 0.85 0.9"),
    ]
    b.add_page(s14)

    # ==================== SLIDE 15: Questions ====================
    s15 = [
        bg,
        text_cmd("/F2", 82, 160, 560, "Questions & Discussion", "1 1 1"),
        text_cmd("/F1", 34, 160, 480, "Next Module: 02_Neural_Network - Mathematical Foundations & PyTorch Implementation", "0.4 0.8 1"),
        text_cmd("/F1", 26, 160, 200, "github.com/Pankaj2512/AI-ML   |   Curated by Pankaj Kumar", "0.6 0.65 0.7")
    ]
    b.add_page(s15)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_pdf = os.path.join(script_dir, "Basic_Info_About_AI.pdf")
    b.build(out_pdf)

if __name__ == "__main__":
    main()
