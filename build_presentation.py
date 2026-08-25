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
        
        # Object 1: Catalog
        objects.append("<< /Type /Catalog /Pages 2 0 R >>")
        
        # Object 2: Pages root
        objects.append(None)
        
        # Object 3: Font Helvetica
        objects.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
        # Object 4: Font Helvetica-Bold
        objects.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")
        # Object 5: Font Helvetica-Oblique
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
            print(f"Generated {filename} successfully ({len(self.pages)} pages).")

def escape_pdf_text(text):
    return text.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')

def draw_bullet(cx, cy, r=6.5, color="1 1 1"):
    # Draw a smooth vector circle
    k = 0.55228475 * r
    return f"""{color} rg
{cx+r:.2f} {cy:.2f} m
{cx+r:.2f} {cy+k:.2f} {cx+k:.2f} {cy+r:.2f} {cx:.2f} {cy+r:.2f} c
{cx-k:.2f} {cy+r:.2f} {cx-r:.2f} {cy+k:.2f} {cx-r:.2f} {cy:.2f} c
{cx-r:.2f} {cy-k:.2f} {cx-k:.2f} {cy-r:.2f} {cx:.2f} {cy-r:.2f} c
{cx+k:.2f} {cy-r:.2f} {cx+r:.2f} {cy-k:.2f} {cx+r:.2f} {cy:.2f} c
f"""

def main():
    builder = PDFBuilder(1920, 1080)
    bg = "0 0 0 rg\n0 0 1920 1080 re\nf"
    
    # ------------------ SLIDE 1: Title ------------------
    slide1 = [
        bg,
        "1 1 1 rg",
        "BT",
        "/F2 92 Tf",
        "160 520 Td",
        f"({escape_pdf_text('AI Orientation')}) Tj",
        "ET",
    ]
    builder.add_page(slide1)
    
    # ------------------ SLIDE 2: Goals ------------------
    slide2 = [
        bg,
        "1 1 1 rg",
        "BT",
        "/F2 82 Tf",
        "160 840 Td",
        f"({escape_pdf_text('Goals')}) Tj",
        "ET",
    ]
    bullets_s2 = [
        "Understand what's really going on in this field, how to adapt",
        "Understand how LLMs actually work",
        "New trends in AI Engineering",
        "How to be up to date, with new things coming everyday"
    ]
    y = 660
    for b in bullets_s2:
        slide2.append(draw_bullet(170, y + 14, r=6.5, color="1 1 1"))
        slide2.extend([
            "1 1 1 rg",
            "BT",
            "/F1 40 Tf",
            f"205 {y} Td",
            f"({escape_pdf_text(b)}) Tj",
            "ET"
        ])
        y -= 95
    builder.add_page(slide2)
    
    # ------------------ SLIDE 3: About Me ------------------
    slide3 = [
        bg,
        # Heading
        "1 1 1 rg",
        "BT",
        "/F2 82 Tf",
        "160 840 Td",
        f"({escape_pdf_text('About Me')}) Tj",
        "ET",
        # Subheading Row: Pankaj Kumar & GitHub
        "1 1 1 rg",
        "BT",
        "/F2 46 Tf",
        "160 745 Td",
        f"({escape_pdf_text('Pankaj Kumar')}) Tj",
        "ET",
        "1 1 1 rg",
        "BT",
        "/F2 40 Tf",
        "1280 745 Td",
        f"({escape_pdf_text('GitHub - @Pankaj2512')}) Tj",
        "ET",
    ]
    
    bullets_s3 = [
        "AI & Automation Engineer at State Street",
        "Working on LLMs, Agentic Systems & Scalable AI Engineering",
        "Curating AI-ML Roadmap & Learning Resources (github.com/Pankaj2512/AI-ML)"
    ]
    y = 610
    for b in bullets_s3:
        slide3.append(draw_bullet(170, y + 14, r=6.5, color="1 1 1"))
        slide3.extend([
            "1 1 1 rg",
            "BT",
            "/F1 40 Tf",
            f"205 {y} Td",
            f"({escape_pdf_text(b)}) Tj",
            "ET"
        ])
        y -= 95
        
    # Interactive / clean state card snippet
    slide3.extend([
        # Card outline
        "0.15 0.15 0.18 rg",
        "160 140 1600 140 re f",
        "0.25 0.28 0.35 RG",
        "2 w",
        "160 140 1600 140 re S",
        # Text in card
        "1 1 1 rg",
        "BT",
        "/F2 30 Tf",
        "200 220 Td",
        f"({escape_pdf_text('State Street | AI & Automation Engineering')}) Tj",
        "ET",
        "0.7 0.75 0.82 rg",
        "BT",
        "/F1 25 Tf",
        "200 175 Td",
        f"({escape_pdf_text('Repo: https://github.com/Pankaj2512/AI-ML  |  Follow & collaborate on GitHub')}) Tj",
        "ET"
    ])
    builder.add_page(slide3)
    
    # ------------------ SLIDE 4: Things to do ------------------
    slide4 = [
        bg,
        "1 1 1 rg",
        "BT",
        "/F2 82 Tf",
        "160 840 Td",
        f"({escape_pdf_text('Things to do')}) Tj",
        "ET",
    ]
    bullets_s4 = [
        "Basic Python",
        "Have a colab account ready",
        "Look at different models available in the market today, explore them",
        "Will try to not keep as much math, if any will be done with intuitions"
    ]
    y = 660
    for b in bullets_s4:
        slide4.append(draw_bullet(170, y + 14, r=6.5, color="1 1 1"))
        slide4.extend([
            "1 1 1 rg",
            "BT",
            "/F1 40 Tf",
            f"205 {y} Td",
            f"({escape_pdf_text(b)}) Tj",
            "ET"
        ])
        y -= 95
    builder.add_page(slide4)
    
    # ------------------ SLIDE 5: Extras ------------------
    slide5 = [
        bg,
        "1 1 1 rg",
        "BT",
        "/F2 82 Tf",
        "160 840 Td",
        f"({escape_pdf_text('Extras')}) Tj",
        "ET",
    ]
    slide5.append(draw_bullet(170, 674, r=6.5, color="1 1 1"))
    slide5.extend([
        "1 1 1 rg",
        "BT",
        "/F1 40 Tf",
        "205 660 Td",
        f"({escape_pdf_text('Free stuff you can try:')}) Tj",
        "ET"
    ])
    extras_sub = ["Opencode", "Gemini CLI"]
    y_sub = 570
    for sub in extras_sub:
        slide5.append(draw_bullet(250, y_sub + 12, r=5.0, color="0.8 0.8 0.8"))
        slide5.extend([
            "0.9 0.9 0.95 rg",
            "BT",
            "/F1 36 Tf",
            f"280 {y_sub} Td",
            f"({escape_pdf_text(sub)}) Tj",
            "ET"
        ])
        y_sub -= 80
    builder.add_page(slide5)
    
    # ------------------ SLIDE 6: Questions ------------------
    slide6 = [
        bg,
        "1 1 1 rg",
        "BT",
        "/F2 82 Tf",
        "160 520 Td",
        f"({escape_pdf_text('Questions')}) Tj",
        "ET"
    ]
    builder.add_page(slide6)
    
    builder.build("/Users/pankajkumar/.gemini/antigravity/scratch/AI-ML/repo/AI_Orientation.pdf")

if __name__ == "__main__":
    main()
