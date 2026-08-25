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

def bullet(cx, cy, r=6.0, color="1 1 1"):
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

    # ==================== SLIDE 2: What is Intelligence? ====================
    s2 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "Deconstructing Intelligence", "1 1 1"),
        card(160, 460, 1600, 240, bg_color="0.06 0.07 0.09", border_color="0.22 0.3 0.45", line_width=2),
        text_cmd("/F2", 34, 210, 610, "Working Definition of Machine Intelligence:", "0.25 0.65 1"),
        text_cmd("/F1", 32, 210, 540, "The capacity of an autonomous computational system to perceive context, generalize from", "0.92 0.94 0.98"),
        text_cmd("/F1", 32, 210, 495, "experience, and execute goal-directed actions across high-dimensional, uncertain domains.", "0.92 0.94 0.98"),
    ]
    traits = [
        ("Contextual Perception", "Extracting meaningful latent signals from unstructured raw sensory data."),
        ("Generalization", "Transferring learned representations to unseen test distributions without failing."),
        ("Goal-Directed Adaptation", "Optimizing decision pathways iteratively through internal loss signals.")
    ]
    y = 350
    for title, desc in traits:
        s2.append(bullet(180, y + 10, r=5.5, color="0.3 0.7 1"))
        s2.append(text_cmd("/F2", 28, 210, y, title + ":", "1 1 1"))
        s2.append(text_cmd("/F1", 28, 520, y, desc, "0.75 0.8 0.85"))
        y -= 70
    b.add_page(s2)

    # ==================== SLIDE 3: What Does It Mean To Learn? ====================
    s3 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "The Core Mechanism of Learning", "1 1 1"),
        text_cmd("/F1", 32, 160, 760, "Learning is not static information storage; it is continuous parameter adjustment via error feedback.", "0.6 0.65 0.75")
    ]
    steps = [
        ("01", "Forward Pass", "Compute predictions based on current internal model parameters (weights W, biases b)."),
        ("02", "Error Calculation", "Quantify divergence between prediction and ground-truth using an objective Loss Function L(theta)."),
        ("03", "Credit Assignment", "Propagate gradient signals backwards through computational layers using chain-rule differentiation."),
        ("04", "Parameter Update", "Nudge parameters against the gradient surface via optimization algorithms (e.g. AdamW).")
    ]
    x_card = 160
    y_card = 520
    for idx, name, detail in steps:
        s3.append(card(x_card, y_card, 780, 160, bg_color="0.07 0.08 0.1", border_color="0.18 0.22 0.3"))
        s3.append(text_cmd("/F2", 28, x_card+30, y_card+105, idx + "  |  " + name, "0.3 0.7 1"))
        s3.append(text_cmd("/F1", 22, x_card+30, y_card+55, detail, "0.8 0.85 0.9"))
        if idx in ["01", "03"]:
            x_card += 820
        else:
            x_card = 160
            y_card -= 190
    b.add_page(s3)

    # ==================== SLIDE 4: Explicit vs Implicit Knowledge ====================
    s4 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "Taxonomy of Knowledge: Explicit vs Implicit", "1 1 1"),
        card(160, 200, 780, 560, bg_color="0.06 0.07 0.09", border_color="0.2 0.25 0.35"),
        text_cmd("/F2", 36, 210, 680, "Explicit Knowledge", "0.3 0.75 1"),
        text_cmd("/F3", 24, 210, 635, "Declarative, symbolic, and easily codified", "0.6 0.65 0.75"),
    ]
    exp_bullets = [
        "Easily documented in tables, if-else logic, & ontologies.",
        "Deterministic: Rules produce exact, repeatable outputs.",
        "Examples: Tax calculation rules, chess piece moves, parsing schemas.",
        "Failure Mode: Brittle when encountering noisy real-world edge cases."
    ]
    y = 540
    for b_item in exp_bullets:
        s4.append(bullet(210, y + 8, r=5.0, color="0.3 0.75 1"))
        s4.append(text_cmd("/F1", 24, 235, y, b_item, "0.85 0.88 0.92"))
        y -= 75

    s4.extend([
        card(980, 200, 780, 560, bg_color="0.06 0.07 0.09", border_color="0.35 0.25 0.45"),
        text_cmd("/F2", 36, 1030, 680, "Implicit (Tacit) Knowledge", "0.85 0.45 1"),
        text_cmd("/F3", 24, 1030, 635, "Intuitive, latent, and non-codifiable", "0.6 0.65 0.75"),
    ])
    imp_bullets = [
        "Knowledge that humans know intuitively but cannot write as rules.",
        "Distributed across millions of high-dimensional latent dimensions.",
        "Examples: Face recognition, humor, tone analysis, aesthetic judgment.",
        "Machine Learning Breakthrough: Captures implicit knowledge from data."
    ]
    y = 540
    for b_item in imp_bullets:
        s4.append(bullet(1030, y + 8, r=5.0, color="0.85 0.45 1"))
        s4.append(text_cmd("/F1", 24, 1055, y, b_item, "0.85 0.88 0.92"))
        y -= 75
    b.add_page(s4)

    # ==================== SLIDE 5: Limitations of Rule-Based AI ====================
    s5 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "Era 1: Why Rule-Based AI Hit a Wall", "1 1 1"),
        text_cmd("/F1", 30, 160, 765, "Early AI relied on Expert Systems - hand-crafted IF-THEN rules designed by domain specialists.", "0.6 0.65 0.75")
    ]
    failures = [
        ("Combinatorial Explosion", "Real-world possibilities grow exponentially. Writing millions of rules is humanly impossible."),
        ("Brittle Edge Cases", "A single unexpected input or slight typo crashes the entire deterministic rule pipeline."),
        ("Contextual Blindness", "Language nuances (e.g. 'Oh great!' said sarcastically) cannot be parsed by keyword matching."),
        ("Subjective Perception", "Describing visual boundaries (what makes a cat a cat) cannot be formalized mathematically in rules.")
    ]
    y = 660
    for title, desc in failures:
        s5.append(card(160, y - 40, 1600, 95, bg_color="0.08 0.08 0.1", border_color="0.2 0.22 0.28"))
        s5.append(text_cmd("/F2", 26, 200, y+15, title, "1 0.4 0.4"))
        s5.append(text_cmd("/F1", 24, 560, y+15, desc, "0.85 0.88 0.92"))
        y -= 125
    b.add_page(s5)

    # ==================== SLIDE 6: AI Hierarchy ====================
    s6 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "The Modern AI Hierarchy", "1 1 1"),
        card(160, 160, 1600, 580, bg_color="0.05 0.06 0.08", border_color="0.2 0.3 0.45", line_width=2),
        text_cmd("/F2", 28, 190, 695, "ARTIFICIAL INTELLIGENCE (Broad Goal: Machines demonstrating intelligent behavior)", "0.3 0.75 1"),
        
        card(200, 190, 1520, 460, bg_color="0.07 0.08 0.11", border_color="0.3 0.4 0.6", line_width=2),
        text_cmd("/F2", 26, 230, 605, "MACHINE LEARNING (Algorithms that learn statistical patterns from data)", "0.4 0.8 1"),
        
        card(240, 220, 1440, 340, bg_color="0.09 0.1 0.14", border_color="0.45 0.3 0.65", line_width=2),
        text_cmd("/F2", 24, 270, 515, "DEEP LEARNING (Multi-layer artificial neural networks extracting hierarchical features)", "0.75 0.5 1"),
        
        card(280, 250, 1360, 220, bg_color="0.12 0.13 0.18", border_color="0.85 0.45 0.95", line_width=2),
        text_cmd("/F2", 24, 310, 420, "GENERATIVE AI & LLMs (Transformers creating novel text, code, audio, and images)", "1 0.5 0.8"),
        text_cmd("/F1", 22, 310, 350, "Foundation Models (GPT-4o, Gemini 2.0, Claude 3.5, Llama 3) & Autonomous Agentic Workflows", "0.8 0.85 0.9")
    ]
    b.add_page(s6)

    # ==================== SLIDE 7: History & AI Winters ====================
    s7 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "The Historical Trajectory of AI", "1 1 1"),
        card(160, 240, 500, 500, bg_color="0.07 0.08 0.1", border_color="0.2 0.25 0.35"),
        text_cmd("/F2", 30, 190, 680, "1970s - 1990s", "1 0.4 0.4"),
        text_cmd("/F2", 26, 190, 635, "The AI Winters", "1 1 1"),
        text_cmd("/F1", 22, 190, 560, "- Overpromised capabilities.", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 190, 500, "- Severe compute shortages.", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 190, 440, "- Expert systems collapsed.", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 190, 380, "- Funding was frozen globally.", "0.7 0.75 0.8"),

        card(710, 240, 500, 500, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5"),
        text_cmd("/F2", 30, 740, 680, "2012 Breakthrough", "0.4 0.8 1"),
        text_cmd("/F2", 26, 740, 635, "The Deep Learning Era", "1 1 1"),
        text_cmd("/F1", 22, 740, 560, "- AlexNet wins ImageNet (2012).", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 740, 500, "- NVIDIA GPU acceleration.", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 740, 440, "- Web-scale labeled datasets.", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 740, 380, "- Convolutional & recurrent nets.", "0.7 0.75 0.8"),

        card(1260, 240, 500, 500, bg_color="0.07 0.08 0.1", border_color="0.45 0.3 0.65"),
        text_cmd("/F2", 30, 1290, 680, "2017 - Present", "0.85 0.45 1"),
        text_cmd("/F2", 26, 1290, 635, "The Transformer Revolution", "1 1 1"),
        text_cmd("/F1", 22, 1290, 560, "- Attention Is All You Need.", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 1290, 500, "- Foundation & frontier LLMs.", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 1290, 440, "- Scaling laws validated.", "0.7 0.75 0.8"),
        text_cmd("/F1", 22, 1290, 380, "- Autonomous Agentic systems.", "0.7 0.75 0.8"),
    ]
    b.add_page(s7)

    # ==================== SLIDE 8: Why Language Is Hard ====================
    s8 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "Why Language is Computationally Hard", "1 1 1"),
        text_cmd("/F1", 32, 160, 760, "Computers demand discrete deterministic values. Human language is continuous, messy & contextual.", "0.6 0.65 0.75")
    ]
    ambiguities = [
        ("Syntactic Ambiguity", "'I saw the astronomer with the telescope.' (Who holds the telescope?)"),
        ("Polysemy & Homonyms", "'He withdrew cash at the bank' vs 'They walked along the river bank.'"),
        ("Idiomatic & Pragmatic Depth", "'Bite the bullet' or 'Spill the beans' cannot be parsed literally word-by-word."),
        ("Coreference & Pronoun Binding", "'The trophy did not fit in the suitcase because it was too large.' (What is 'it'?)")
    ]
    y = 650
    for title, example in ambiguities:
        s8.append(card(160, y - 35, 1600, 90, bg_color="0.08 0.08 0.1", border_color="0.22 0.26 0.35"))
        s8.append(text_cmd("/F2", 26, 200, y+15, title, "0.35 0.75 1"))
        s8.append(text_cmd("/F1", 24, 640, y+15, example, "0.85 0.88 0.92"))
        y -= 120
    b.add_page(s8)

    # ==================== SLIDE 9: Word Embeddings ====================
    s9 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "Representing Words as Dense Vectors", "1 1 1"),
        text_cmd("/F1", 30, 160, 765, "The fundamental bridge: Mapping discrete vocabulary tokens to points in continuous vector space.", "0.6 0.65 0.75"),
        card(160, 450, 1600, 240, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5"),
        text_cmd("/F2", 30, 200, 625, "Word Vector Representation (Embedding Dimensions)", "0.4 0.8 1"),
        text_cmd("/F1", 26, 200, 565, "Token: 'King'   -->  [ +0.89 (Royalty),  +0.92 (Masculinity),  -0.12 (Edibility), ... ]", "0.9 0.92 0.96"),
        text_cmd("/F1", 26, 200, 515, "Token: 'Queen'  -->  [ +0.88 (Royalty),  -0.90 (Masculinity),  -0.10 (Edibility), ... ]", "0.9 0.92 0.96"),
        text_cmd("/F1", 26, 200, 465, "Token: 'Apple'  -->  [ -0.95 (Royalty),   0.00 (Masculinity),  +0.96 (Edibility), ... ]", "0.9 0.92 0.96"),
        card(160, 180, 1600, 220, bg_color="0.08 0.09 0.12", border_color="0.35 0.25 0.45"),
        text_cmd("/F2", 28, 200, 340, "Semantic Vector Arithmetic", "0.85 0.45 1"),
        text_cmd("/F1", 26, 200, 280, "Vector('King') - Vector('Man') + Vector('Woman')  ~=  Vector('Queen')", "0.85 0.88 0.92"),
        text_cmd("/F1", 22, 200, 230, "Geometric distance (cosine similarity) measures semantic affinity between concepts.", "0.7 0.75 0.8")
    ]
    b.add_page(s9)

    # ==================== SLIDE 10: RNN Limitations ====================
    s10 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "Sequential Processing & The RNN Bottleneck", "1 1 1"),
        text_cmd("/F1", 30, 160, 765, "Prior to Transformers, Recurrent Neural Networks (RNNs/LSTMs) processed text word-by-word sequentially.", "0.6 0.65 0.75"),
        card(160, 480, 1600, 220, bg_color="0.08 0.07 0.08", border_color="0.5 0.25 0.25"),
        text_cmd("/F2", 28, 200, 635, "Problem 1: Vanishing Gradients & Catastrophic Forgetting", "1 0.45 0.45"),
        text_cmd("/F1", 24, 200, 575, "'The author, whose books on distributed computing were translated into 40 languages, [was/were] honored.'", "0.85 0.88 0.92"),
        text_cmd("/F1", 22, 200, 525, "By compressing all prior history into a single fixed hidden state vector h_t, information degrades over distance.", "0.7 0.75 0.8"),
        card(160, 200, 1600, 220, bg_color="0.08 0.07 0.08", border_color="0.5 0.25 0.25"),
        text_cmd("/F2", 28, 200, 355, "Problem 2: No GPU Parallelization during Training", "1 0.45 0.45"),
        text_cmd("/F1", 24, 200, 295, "Step t cannot compute until step t-1 completes. This created a hard wall preventing scale on massive clusters.", "0.85 0.88 0.92"),
        text_cmd("/F1", 22, 200, 245, "Result: Training on trillions of tokens was computationally intractable.", "0.7 0.75 0.8")
    ]
    b.add_page(s10)

    # ==================== SLIDE 11: Transformer Paradigm ====================
    s11 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "The Transformer Paradigm: Self-Attention", "1 1 1"),
        text_cmd("/F1", 30, 160, 765, "Vaswani et al. (2017) discarded recurrence entirely in favor of global pairwise Attention.", "0.6 0.65 0.75"),
        card(160, 220, 500, 500, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5"),
        text_cmd("/F2", 28, 190, 660, "Global Receptive Field", "0.35 0.75 1"),
        text_cmd("/F1", 22, 190, 580, "Every token attends to every", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 190, 540, "other token simultaneously", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 190, 500, "in O(1) path length,", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 190, 460, "eliminating long-range", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 190, 420, "memory loss.", "0.75 0.8 0.85"),

        card(710, 220, 500, 500, bg_color="0.06 0.07 0.09", border_color="0.35 0.45 0.6"),
        text_cmd("/F2", 28, 740, 660, "Massive Parallelism", "0.4 0.85 1"),
        text_cmd("/F1", 22, 740, 580, "Whole sequence matrices", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 740, 540, "compute concurrently via", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 740, 500, "matrix multiplications", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 740, 460, "(GEMM) optimized for GPU", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 740, 420, "tensor cores.", "0.75 0.8 0.85"),

        card(1260, 220, 500, 500, bg_color="0.06 0.07 0.09", border_color="0.45 0.3 0.65"),
        text_cmd("/F2", 28, 1290, 660, "Dynamic Context", "0.85 0.45 1"),
        text_cmd("/F1", 22, 1290, 580, "Token embeddings update", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 1290, 540, "dynamically based on the", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 1290, 500, "exact contextual meaning", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 1290, 460, "of surrounding words.", "0.75 0.8 0.85"),
    ]
    b.add_page(s11)

    # ==================== SLIDE 12: Attention in Action ====================
    s12 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "How Attention Resolves Context", "1 1 1"),
        card(160, 480, 1600, 240, bg_color="0.07 0.08 0.1", border_color="0.25 0.35 0.5"),
        text_cmd("/F2", 26, 200, 655, "Sentence A:", "0.35 0.75 1"),
        text_cmd("/F1", 28, 200, 595, "'The animal did not cross the street because it was too tired.'", "0.92 0.94 0.98"),
        text_cmd("/F1", 22, 200, 535, "--> Attention weights dynamically link 'it' with 'animal' based on the adjective 'tired'.", "0.6 0.7 0.8"),

        card(160, 180, 1600, 240, bg_color="0.07 0.08 0.1", border_color="0.35 0.25 0.45"),
        text_cmd("/F2", 26, 200, 355, "Sentence B (Single word change):", "0.85 0.45 1"),
        text_cmd("/F1", 28, 200, 295, "'The animal did not cross the street because it was too wide.'", "0.92 0.94 0.98"),
        text_cmd("/F1", 22, 200, 235, "--> Attention weights instantly re-route 'it' to 'street' based on the spatial property 'wide'.", "0.6 0.7 0.8")
    ]
    b.add_page(s12)

    # ==================== SLIDE 13: Autoregressive LLMs ====================
    s13 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "Autoregressive Large Language Models", "1 1 1"),
        text_cmd("/F1", 30, 160, 765, "How simple next-token prediction gives rise to general-purpose intelligence.", "0.6 0.65 0.75"),
        card(160, 360, 500, 340, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5"),
        text_cmd("/F2", 28, 190, 635, "1. Scaled Architecture", "0.35 0.75 1"),
        text_cmd("/F1", 22, 190, 555, "Decoder-only Transformer", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 190, 510, "stacks with billions to", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 190, 465, "trillions of parameters.", "0.8 0.85 0.9"),

        card(710, 360, 500, 340, bg_color="0.06 0.07 0.09", border_color="0.35 0.45 0.6"),
        text_cmd("/F2", 28, 740, 635, "2. Massive Pretraining", "0.4 0.85 1"),
        text_cmd("/F1", 22, 740, 555, "Trained over trillions of", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 740, 510, "tokens of code, books,", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 740, 465, "and high-quality web data.", "0.8 0.85 0.9"),

        card(1260, 360, 500, 340, bg_color="0.06 0.07 0.09", border_color="0.45 0.3 0.65"),
        text_cmd("/F2", 28, 1290, 635, "3. Objective Function", "0.85 0.45 1"),
        text_cmd("/F1", 22, 1290, 555, "Max-likelihood next token", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1290, 510, "prediction: P(w_t | w_<t).", "0.8 0.85 0.9"),
        text_cmd("/F1", 22, 1290, 465, "Forces deep world modeling.", "0.8 0.85 0.9"),

        card(160, 160, 1600, 150, bg_color="0.08 0.09 0.12", border_color="0.25 0.3 0.4"),
        text_cmd("/F2", 24, 200, 245, "Key Insight: To accurately predict the next word across human literature, the model must", "0.92 0.95 1"),
        text_cmd("/F1", 22, 200, 200, "learn syntax, factual encyclopedic knowledge, mathematics, causal relations, and deductive logic.", "0.7 0.75 0.85")
    ]
    b.add_page(s13)

    # ==================== SLIDE 14: Frontier 2024 - 2026 ====================
    s14 = [
        bg,
        text_cmd("/F2", 76, 160, 840, "The Modern Frontier: 2024 - 2026", "1 1 1"),
        card(160, 220, 500, 520, bg_color="0.06 0.07 0.09", border_color="0.25 0.35 0.5"),
        text_cmd("/F2", 30, 190, 670, "Native Multimodality", "0.35 0.75 1"),
        text_cmd("/F1", 22, 190, 590, "- Unified token spaces for", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 190, 545, "  text, vision, audio & code.", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 190, 490, "- Real-time speech-to-speech", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 190, 445, "  and video understanding.", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 190, 390, "- Cross-modal reasoning.", "0.75 0.8 0.85"),

        card(710, 220, 500, 520, bg_color="0.06 0.07 0.09", border_color="0.35 0.45 0.6"),
        text_cmd("/F2", 30, 740, 670, "Test-Time Reasoning", "0.4 0.85 1"),
        text_cmd("/F1", 22, 740, 590, "- Deliberative Chain-of-Thought", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 740, 545, "  prior to final generation.", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 740, 490, "- Verifier-guided search", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 740, 445, "  (MCTS, RL verification).", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 740, 390, "- Massive gains on STEM & code.", "0.75 0.8 0.85"),

        card(1260, 220, 500, 520, bg_color="0.06 0.07 0.09", border_color="0.45 0.3 0.65"),
        text_cmd("/F2", 30, 1290, 670, "Autonomous Agents", "0.85 0.45 1"),
        text_cmd("/F1", 22, 1290, 590, "- Moving from chatbots to", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 1290, 545, "  goal-directed action execution.", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 1290, 490, "- Tool use, API orchestration,", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 1290, 445, "  and persistent memory.", "0.75 0.8 0.85"),
        text_cmd("/F1", 22, 1290, 390, "- Multi-agent collaborative graphs.", "0.75 0.8 0.85"),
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
