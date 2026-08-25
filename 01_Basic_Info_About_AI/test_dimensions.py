# Let's approximate character width in Helvetica (avg ~0.55 of font size)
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

print(wrap_text("Compute predictions based on current internal model parameters (weights W, biases b).", 48))
print(wrap_text("Quantify divergence between prediction and ground-truth using an objective Loss Function L(theta).", 48))
