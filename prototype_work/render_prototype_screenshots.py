from __future__ import annotations

import json
import math
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "prototype_work" / "reference_wireframes"
OUT_DIR = ROOT / "prototype_work" / "prototype_output" / "screenshots"
MANIFEST = ROOT / "prototype_work" / "prototype_output" / "manifest" / "screenshot_manifest.json"
WIDTH, HEIGHT = 1600, 900

COLORS = {
    "bg": "#f4f7fb",
    "card": "#ffffff",
    "panel": "#f8fbff",
    "border": "#d9e2ef",
    "muted": "#64748b",
    "text": "#10233f",
    "navy": "#0d2340",
    "blue": "#2563eb",
    "blue2": "#dbeafe",
    "green": "#16a34a",
    "red": "#dc2626",
    "amber": "#f59e0b",
}


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


F = {
    "tiny": font(13),
    "small": font(16),
    "body": font(19),
    "body_b": font(19, True),
    "section": font(22, True),
    "screen": font(30, True),
    "title": font(48, True),
}


def rounded(draw, box, fill, outline=COLORS["border"], radius=16, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def text(draw, xy, value, fill=COLORS["text"], f="body", max_width=None):
    x, y = xy
    if max_width is None:
        draw.text((x, y), value, fill=fill, font=F[f])
        return y + F[f].size + 6
    words = value.split()
    line = ""
    for word in words:
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=F[f]) <= max_width:
            line = trial
        else:
            draw.text((x, y), line, fill=fill, font=F[f])
            y += F[f].size + 8
            line = word
    if line:
        draw.text((x, y), line, fill=fill, font=F[f])
        y += F[f].size + 8
    return y


def button(draw, box, label, primary=False, danger=False):
    fill = COLORS["red"] if danger else COLORS["blue"] if primary else "#ffffff"
    outline = fill if primary or danger else COLORS["border"]
    label_fill = "#ffffff" if primary or danger else "#1f3d68"
    rounded(draw, box, fill, outline, 10)
    tw = draw.textlength(label, font=F["body_b"])
    draw.text((box[0] + (box[2] - box[0] - tw) / 2, box[1] + 11), label, fill=label_fill, font=F["body_b"])


def field(draw, box, label):
    rounded(draw, box, "#ffffff", COLORS["border"], 10)
    draw.text((box[0] + 14, box[1] + 12), label, fill="#8a97aa", font=F["body"])


def card(draw, box, title=None):
    rounded(draw, box, COLORS["card"], COLORS["border"], 18)
    if title:
        draw.text((box[0] + 22, box[1] + 18), title, fill=COLORS["text"], font=F["section"])


def panel(draw, box, title=None, fill=COLORS["panel"]):
    rounded(draw, box, fill, COLORS["border"], 14)
    if title:
        draw.text((box[0] + 16, box[1] + 14), title, fill=COLORS["text"], font=F["body_b"])


def topbar(draw, title):
    draw.rectangle((0, 0, WIDTH, 64), fill="#ffffff")
    draw.line((0, 64, WIDTH, 64), fill=COLORS["border"], width=1)
    draw.text((24, 18), "Bookr", fill=COLORS["text"], font=F["section"])
    draw.text((160, 16), title, fill=COLORS["text"], font=F["section"])
    field(draw, (650, 13, 1030, 51), "Search textbooks, topics, notes...")
    draw.ellipse((1410, 18, 1442, 50), fill=COLORS["blue2"], outline=COLORS["border"])
    draw.text((1452, 19), "Mohammad", fill=COLORS["muted"], font=F["body"])


def sidebar(draw, active):
    draw.rectangle((0, 64, 190, HEIGHT - 34), fill="#ffffff")
    draw.line((190, 64, 190, HEIGHT - 34), fill=COLORS["border"])
    nav = ["Dashboard", "Library", "Upload Textbook", "Recent Books", "Notifications", "Settings"]
    y = 92
    for item in nav:
        is_active = item == active
        fill = "#e8f1ff" if is_active else "#ffffff"
        rounded(draw, (18, y, 172, y + 42), fill, fill, 12)
        draw.text((34, y + 10), item, fill=COLORS["blue"] if is_active else "#334155", font=F["body_b"] if is_active else F["body"])
        y += 54
    draw.text((24, HEIGHT - 76), "Bookr Prototype", fill=COLORS["muted"], font=F["small"])


def footer(draw):
    draw.rectangle((0, HEIGHT - 34, WIDTH, HEIGHT), fill="#ffffff")
    draw.line((0, HEIGHT - 34, WIDTH, HEIGHT - 34), fill=COLORS["border"])
    draw.text((24, HEIGHT - 27), "Ready | Local workspace | AI responses grounded in selected textbook context", fill=COLORS["muted"], font=F["tiny"])


def shell(title, active):
    img = Image.new("RGB", (WIDTH, HEIGHT), COLORS["bg"])
    draw = ImageDraw.Draw(img)
    topbar(draw, title)
    sidebar(draw, active)
    footer(draw)
    return img, draw


def simple_window(title="Bookr"):
    img = Image.new("RGB", (WIDTH, HEIGHT), COLORS["bg"])
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, WIDTH, 42), fill="#ffffff")
    d.line((0, 42, WIDTH, 42), fill=COLORS["border"])
    d.text((18, 10), title, fill=COLORS["text"], font=F["small"])
    d.text((1510, 10), "—  □  ×", fill=COLORS["muted"], font=F["small"])
    return img, d


def content_title(draw, title, action=None):
    draw.text((224, 92), title, fill=COLORS["text"], font=F["screen"])
    if action:
        button(draw, (1350, 88, 1548, 134), action, primary=False)


def book_card(draw, x, y, title, progress, color="#dbeafe"):
    card(draw, (x, y, x + 285, y + 215))
    rounded(draw, (x + 20, y + 50, x + 92, y + 145), color, "#abc3e8", 10)
    draw.text((x + 108, y + 54), title, fill=COLORS["text"], font=F["body_b"])
    draw.text((x + 108, y + 86), "Processed | Last page saved", fill=COLORS["muted"], font=F["small"])
    progress_bar(draw, (x + 108, y + 124, x + 250, y + 136), progress)
    button(draw, (x + 108, y + 152, x + 242, y + 190), "Open")


def progress_bar(draw, box, value, color=COLORS["blue"]):
    rounded(draw, box, "#e8eef7", "#e8eef7", 99)
    w = int((box[2] - box[0]) * value)
    rounded(draw, (box[0], box[1], box[0] + w, box[3]), color, color, 99)


def bullets(draw, x, y, items, width=360):
    for item in items:
        y = text(draw, (x, y), "• " + item, COLORS["muted"], "body", width)
    return y


def table_rows(draw, x, y, w, rows):
    for row in rows:
        panel(draw, (x, y, x + w, y + 46))
        draw.text((x + 14, y + 12), row, fill=COLORS["muted"], font=F["small"])
        y += 56
    return y


def diagram(draw, box):
    panel(draw, box)
    x1, y1, x2, y2 = box
    nodes = []
    for i in range(4):
        nx = x1 + 72 + i * 112
        ny = y1 + 82
        rounded(draw, (nx, ny, nx + 82, ny + 54), COLORS["blue2"], "#93b4e8", 10)
        draw.text((nx + 20, ny + 16), f"B{i+1}", fill=COLORS["text"], font=F["small"])
        nodes.append((nx, ny))
        if i:
            draw.line((nx - 30, ny + 27, nx, ny + 27), fill="#7aa2dc", width=3)
    draw.text((x1 + 24, y1 + 22), "Generated concept relationship", fill=COLORS["text"], font=F["body_b"])


def startup():
    img, d = simple_window()
    d.text((WIDTH/2 - 72, 290), "Bookr", fill=COLORS["navy"], font=F["title"])
    d.text((WIDTH/2 - 96, 348), "AI Study Assistant", fill=COLORS["muted"], font=F["body"])
    progress_bar(d, (WIDTH/2 - 210, 405, WIDTH/2 + 210, 422), .64)
    # "Loading processing engine..." is slightly shorter, so offset x by 115 instead of 135
    d.text((WIDTH/2 - 115, 445), "Loading processing engine...", fill=COLORS["muted"], font=F["body"])
    d.text((WIDTH/2 - 82, 805), "Version 1.0 Prototype", fill=COLORS["muted"], font=F["small"])
    return img


def auth(kind):
    img, d = simple_window()
    title = {"login": "Login", "register": "Create Account", "password_reset": "Reset Password"}[kind]
    form = (520, 150, 930, 670)
    card(d, form)
    d.text((form[0]+35, form[1]+28), title, fill=COLORS["text"], font=F["screen"])
    y = form[1] + 86
    if kind == "register":
        for label in ["Full name", "Username", "Password", "Confirm password"]:
            field(d, (form[0]+35, y, form[2]-35, y+48), label); y += 64
        button(d, (form[0]+35, y+8, form[2]-35, y+56), "Create Account", primary=True)
        button(d, (form[0]+35, y+72, form[2]-35, y+118), "Already have an account? Login")
    elif kind == "password_reset":
        for label in ["Username", "Local verification hint", "New password", "Confirm new password"]:
            field(d, (form[0]+35, y, form[2]-35, y+48), label); y += 64
        button(d, (form[0]+35, y+8, form[2]-35, y+56), "Reset Password", primary=True)
        button(d, (form[0]+35, y+72, form[2]-35, y+118), "Back to Login")
    else:
        for label in ["Username", "Password"]:
            field(d, (form[0]+35, y, form[2]-35, y+48), label); y += 64
        d.text((form[0]+35, y), "☑ Remember me on this device", fill=COLORS["muted"], font=F["small"])
        button(d, (form[0]+35, y+40, form[2]-35, y+88), "Login", primary=True)
        button(d, (form[0]+35, y+104, form[2]-35, y+150), "Create Account / Forgot Password")
    value = (970, 170, 1285, 560)
    card(d, value, "Study smarter with Bookr")
    table_rows(d, value[0]+22, value[1]+70, 270, ["Upload textbooks", "Ask AI questions", "Generate quizzes", "Summarize chapters"])
    footer(d)
    return img


def dashboard(title="Dashboard"):
    img, d = shell(title, "Library" if title == "Library" else "Dashboard")
    content_title(d, "My Textbooks", "Upload Textbook")
    for i, (v, l) in enumerate([("6", "Processed textbooks"), ("42%", "Average progress"), ("18", "AI notes saved")]):
        card(d, (224 + i*285, 150, 490 + i*285, 245))
        d.text((244 + i*285, 170), v, fill=COLORS["text"], font=F["screen"])
        d.text((244 + i*285, 208), l, fill=COLORS["muted"], font=F["small"])
    titles = ["Data Structures and Algorithms", "Discrete Mathematics", "Operating Systems", "Computer Networks", "Software Engineering", "Database Systems"]
    for i, t in enumerate(titles):
        book_card(d, 224 + (i % 3)*310, 280 + (i // 3)*240, t, .28 + i*.08, "#dbeafe" if i % 2 == 0 else "#e0f2fe")
    card(d, (1190, 150, 1550, 760), "Continue Studying")
    d.text((1215, 215), "Data Structures and Algorithms", fill=COLORS["text"], font=F["section"])
    d.text((1215, 252), "Chapter 5: Hash Tables | Page 124", fill=COLORS["muted"], font=F["body"])
    progress_bar(d, (1215, 304, 1515, 320), .64)
    button(d, (1215, 352, 1515, 402), "Continue", primary=True)
    panel(d, (1215, 448, 1515, 640), "Recent AI Activity")
    table_rows(d, 1232, 498, 266, ["Explain Hash Collisions", "Quiz: Chapter 5", "Summary: Graphs"])
    return img


def upload():
    img, d = shell("Upload Textbook", "Upload Textbook")
    content_title(d, "Upload Textbook", "Back to Dashboard")
    card(d, (224, 155, 1050, 720), "PDF Upload")
    rounded(d, (280, 240, 990, 430), "#f8fbff", "#b8c8df", 18)
    d.text((545, 300), "Drop a PDF textbook here", fill=COLORS["text"], font=F["section"])
    button(d, (645, 352, 835, 402), "Choose PDF", primary=True)
    panel(d, (280, 470, 990, 650), "File Information")
    table_rows(d, 300, 525, 650, ["DataStructures_Ch5.pdf | 148 MB | 642 pages", "Ready for local processing"])
    card(d, (1080, 155, 1550, 720), "What Bookr Will Do")
    table_rows(d, 1105, 220, 410, ["Extract text and headings", "Detect images and tables", "Create generated index", "Prepare AI context map"])
    button(d, (1105, 635, 1515, 685), "Start Processing", primary=True)
    return img


def processing(failed=False):
    img, d = shell("Processing Failed" if failed else "Processing Progress", "Upload Textbook")
    content_title(d, "Processing Failed" if failed else "Processing Textbook", "Back to Dashboard" if failed else "Run in Background")
    card(d, (224, 155, 1035, 740), "Data Structures and Algorithms")
    if failed:
        d.text((255, 220), "Processing failed", fill=COLORS["red"], font=F["screen"])
        panel(d, (255, 290, 990, 400), "Failed Step", "#fef2f2")
        text(d, (280, 342), "Image classification service did not return a valid response.", COLORS["muted"], "body", 650)
        panel(d, (255, 430, 990, 555), "Possible Reason", "#fff7ed")
        text(d, (280, 482), "The PDF may contain unsupported scanned pages or damaged embedded images.", COLORS["muted"], "body", 650)
        button(d, (255, 605, 460, 655), "Retry Processing", primary=True)
        button(d, (480, 605, 730, 655), "Choose Another File")
    else:
        d.text((255, 220), "68% complete", fill=COLORS["text"], font=F["screen"])
        progress_bar(d, (255, 270, 990, 290), .68)
        table_rows(d, 255, 330, 735, ["✓ PDF uploaded", "✓ Text extracted", "✓ Images detected", "• Generating textbook structure", "○ Building AI context", "○ Saving metadata"])
        button(d, (255, 665, 470, 715), "Run in Background")
        button(d, (490, 665, 690, 715), "Cancel", danger=True)
    card(d, (1065, 155, 1550, 740), "Processing Log")
    table_rows(d, 1090, 220, 425, ["09:14 Loaded document", "09:15 Extracted 642 pages", "09:18 Detected 84 figures", "09:21 Building chapter tree", "09:24 Saving local metadata"])
    return img


def details():
    img, d = shell("Book Details", "Library")
    content_title(d, "Book Details", "Reprocess")
    card(d, (224, 155, 520, 470), "Book")
    rounded(d, (255, 215, 390, 390), "#dbeafe", "#abc3e8", 12)
    d.text((410, 225), "Data Structures\nand Algorithms", fill=COLORS["text"], font=F["section"])
    d.text((410, 305), "642 pages\n16 chapters\nLast opened today", fill=COLORS["muted"], font=F["small"])
    card(d, (550, 155, 1045, 470), "Reading Progress")
    progress_bar(d, (580, 245, 1000, 264), .64)
    d.text((580, 292), "Last opened: Page 124, Chapter 5: Hash Tables", fill=COLORS["muted"], font=F["body"])
    button(d, (580, 355, 780, 405), "Continue", primary=True)
    card(d, (1075, 155, 1550, 470), "Generated Structure")
    bullets(d, 1100, 220, ["Arrays and Lists", "Trees and Graphs", "Hash Tables", "Sorting Algorithms"])
    card(d, (224, 500, 1550, 760), "Recent AI Activity")
    table_rows(d, 250, 565, 1250, ["Explain Hash Collisions | May 23", "Quiz: Chapter 5 | May 22", "Summary: Graph Traversal | May 21"])
    return img


def reader(selection=False):
    img, d = shell("Text Selection" if selection else "Main PDF Reader", "Library")
    content_title(d, "Data Structures and Algorithms", "Back to Library")
    card(d, (210, 150, 360, 785), "Pages")
    for i in range(6):
        panel(d, (236, 210 + i*88, 334, 278 + i*88), f"P{121+i}")
    card(d, (385, 150, 1135, 785))
    for i, b in enumerate(["Index", "Search", "Zoom -", "100%", "Zoom +", "Bookmark"]):
        button(d, (415 + i*112, 178, 510 + i*112, 218), b)
    panel(d, (430, 250, 1090, 720), "Chapter 5: Hash Tables")
    text(d, (460, 315), "Hash tables are data structures that store key-value pairs. A hash function maps each key to an index in an array. When two keys map to the same index, a collision occurs. Collision handling methods include chaining and open addressing.", COLORS["text"], "body", 580)
    if selection:
        rounded(d, (460, 428, 1040, 464), "#dbeafe", "#93b4e8", 10)
        d.text((475, 436), "Selected: collision handling methods include chaining and open addressing.", fill=COLORS["blue"], font=F["body_b"])
    diagram(d, (500, 505, 1020, 680))
    card(d, (1160, 150, 1550, 785), "AI Study Tools")
    y = 215
    for i, b in enumerate(["Explain", "Ask", "Summarize", "Quiz", "Generate Visual"]):
        button(d, (1190, y, 1520, y+44), b, primary=(i == 0)); y += 58
    panel(d, (1190, 545, 1520, 640), "Current Selection")
    text(d, (1210, 590), "Hash tables provide average constant-time lookup...", COLORS["muted"], "small", 285)
    if selection:
        card(d, (690, 330, 960, 650), "Selected Text Actions")
        y = 390
        for i, b in enumerate(["Explain Selection", "Ask AI", "Summarize", "Generate Quiz", "Generate Visual"]):
            button(d, (720, y, 930, y+42), b, primary=i == 0); y += 52
    return img


def index():
    img, d = shell("Auto-Generated Index", "Library")
    content_title(d, "Auto-Generated Index", "Back to Reader")
    card(d, (224, 155, 600, 760), "Book Structure")
    table_rows(d, 250, 220, 320, ["Module 1: Foundations", "Chapter 3: Trees", "Chapter 4: Graphs", "Chapter 5: Hash Tables", "Topic: Collision Handling", "Topic: Open Addressing"])
    card(d, (630, 155, 1185, 760), "Selected Section Details")
    d.text((660, 220), "Chapter 5: Hash Tables", fill=COLORS["text"], font=F["screen"])
    text(d, (660, 270), "Pages 119-148 | 8 topics | 12 detected keywords", COLORS["muted"], "body", 460)
    panel(d, (660, 330, 1145, 560), "Preview")
    text(d, (684, 385), "Hash tables store key-value pairs and use a hash function to compute efficient indexes. This section covers collisions, chaining, and load factor.", COLORS["muted"], "body", 420)
    button(d, (660, 620, 860, 670), "Open in Reader", primary=True)
    button(d, (880, 620, 1040, 670), "Ask AI")
    card(d, (1215, 155, 1550, 760), "Index Summary")
    table_rows(d, 1240, 220, 270, ["16 Chapters", "87 Topics", "210 Keywords", "42 Figures"])
    return img


def search_inside():
    img, d = shell("Search Inside Book", "Library")
    content_title(d, "Search Inside Book", "Back to Reader")
    card(d, (224, 155, 470, 760), "Filters")
    table_rows(d, 250, 220, 190, ["Text passages", "Figures", "Tables", "Definitions", "Equations"])
    card(d, (500, 155, 1045, 760), "Search Results")
    field(d, (530, 215, 1015, 265), "hash table collision")
    table_rows(d, 530, 300, 485, ["Chapter 5: Collision Handling | Page 128", "Definition: Load Factor | Page 132", "Figure 5.4: Chaining Diagram | Page 136", "Table: Hash Function Comparison | Page 141"])
    card(d, (1075, 155, 1550, 760), "Selected Result Preview")
    text(d, (1105, 220), "Collision handling is required when two keys map to the same bucket. Bookr can explain this passage using only Chapter 5.", COLORS["muted"], "body", 390)
    button(d, (1105, 395, 1305, 445), "Open Result", primary=True)
    button(d, (1320, 395, 1515, 445), "Ask AI")
    return img


def visual_viewer():
    img, d = shell("Visual Viewer", "Library")
    content_title(d, "Image / Diagram / Table Viewer", "Back to Reader")
    card(d, (224, 155, 450, 760), "Visual Filters")
    table_rows(d, 250, 220, 160, ["Diagrams", "Tables", "Equations", "Figures"])
    card(d, (480, 155, 1055, 760), "Extracted Visual Gallery")
    for i in range(8):
        x = 510 + (i % 4) * 130
        y = 225 + (i // 4) * 170
        panel(d, (x, y, x+110, y+130), f"Figure {i+1}")
        diagram(d, (x+10, y+45, x+100, y+112))
    card(d, (1085, 155, 1550, 760), "Selected Visual")
    diagram(d, (1120, 235, 1515, 455))
    text(d, (1120, 485), "Source: Page 136 | Caption: Chaining collision strategy", COLORS["muted"], "body", 360)
    button(d, (1120, 590, 1320, 640), "Explain Visual", primary=True)
    button(d, (1340, 590, 1515, 640), "Export")
    return img


def ai(kind):
    img, d = shell("AI " + kind, "Library")
    content_title(d, "AI " + kind, "Change Scope")
    card(d, (224, 155, 500, 760), "Current Context")
    table_rows(d, 250, 220, 220, ["Data Structures and Algorithms", "Chapter 5: Hash Tables", "Pages 119-148"])
    card(d, (530, 155, 1155, 760), {"Explain": "Structured Explanation", "Ask Chat": "AI Chat", "Summarize": "Generated Summary"}[kind])
    if kind == "Ask Chat":
        rows = ["Student: Why does load factor matter?", "Bookr AI: It measures how full the table is and predicts collision risk.", "Student: Give me a simple example."]
        table_rows(d, 560, 230, 555, rows)
        field(d, (560, 650, 1115, 705), "Ask a follow-up question...")
    elif kind == "Summarize":
        bullets(d, 560, 230, ["Hash tables support fast key-value lookup.", "Collision handling keeps entries retrievable.", "Load factor decides when resizing is needed.", "Chaining and open addressing are common strategies."], 540)
        panel(d, (560, 470, 1115, 620), "Key Concepts")
        table_rows(d, 585, 520, 500, ["Hash function", "Bucket", "Collision", "Load factor"])
    else:
        text(d, (560, 230), "A hash table uses a hash function to map keys to array indexes. Collisions happen when different keys produce the same index. Chaining solves this by storing multiple entries in a linked list at the same bucket.", COLORS["text"], "body", 545)
        panel(d, (560, 430, 1115, 585), "Related Terms")
        table_rows(d, 585, 480, 500, ["Hash function", "Collision", "Chaining", "Load factor"])
    button(d, (560, 675, 760, 725), "Save Note", primary=True)
    card(d, (1185, 155, 1550, 760), "Source References")
    table_rows(d, 1210, 220, 300, ["Page 124: Hash function", "Page 128: Collision handling", "Page 132: Load factor"])
    return img


def quiz_setup():
    img, d = shell("Quiz Setup", "Library")
    content_title(d, "Quiz Generation Setup", "Cancel")
    card(d, (224, 155, 980, 760), "Quiz Setup")
    for i, label in enumerate(["Scope: Chapter 5 Hash Tables", "Difficulty: Medium", "Questions: 10", "Time limit: 15 minutes"]):
        field(d, (260, 225+i*74, 915, 276+i*74), label)
    table_rows(d, 260, 545, 655, ["☑ Multiple choice", "☑ True / False", "☑ Short answer", "☑ Include explanations"])
    button(d, (260, 700, 500, 750), "Generate Quiz", primary=True)
    card(d, (1010, 155, 1550, 760), "Quiz Summary")
    bullets(d, 1040, 225, ["10 questions", "15 minutes", "Grounded in Chapter 5", "Includes explanations after grading"])
    return img


def quiz_taking():
    img, d = shell("Quiz Taking", "Library")
    content_title(d, "Quiz Taking", "Exit Quiz")
    card(d, (224, 155, 500, 760), "Question Navigator")
    table_rows(d, 250, 220, 220, ["1 Answered", "2 Current", "3 Not answered", "4 Flagged", "5 Not answered"])
    card(d, (530, 155, 1125, 760), "Question 2 of 10")
    text(d, (560, 230), "Which collision strategy stores multiple values at the same bucket using an auxiliary list?", COLORS["text"], "section", 530)
    table_rows(d, 560, 340, 520, ["○ Linear probing", "● Chaining", "○ Binary search", "○ Heap indexing"])
    button(d, (560, 650, 735, 700), "Previous")
    button(d, (755, 650, 955, 700), "Save Answer", primary=True)
    button(d, (975, 650, 1100, 700), "Submit", danger=True)
    card(d, (1155, 155, 1550, 760), "Reference Context")
    text(d, (1185, 220), "Chapter 5 explains chaining as a collision handling technique where each bucket can contain multiple entries.", COLORS["muted"], "body", 320)
    d.text((1185, 420), "Timer: 10:43", fill=COLORS["text"], font=F["screen"])
    return img


def quiz_results():
    img, d = shell("Quiz Results", "Library")
    content_title(d, "Quiz Results / Grading", "Return to Book")
    for i, (v, l) in enumerate([("8/10", "Score"), ("80%", "Percentage"), ("12:40", "Time spent")]):
        card(d, (224+i*300, 155, 500+i*300, 250))
        d.text((248+i*300, 175), v, fill=COLORS["text"], font=F["screen"])
        d.text((248+i*300, 215), l, fill=COLORS["muted"], font=F["small"])
    card(d, (224, 285, 1100, 760), "Question Review")
    table_rows(d, 250, 350, 810, ["Q1 Correct | Hash function", "Q2 Correct | Chaining", "Q3 Needs review | Load factor", "Q4 Correct | Resizing"])
    panel(d, (250, 590, 1060, 720), "Explanation")
    text(d, (275, 642), "The correct answer is chaining because each bucket can point to a list of entries that share the same hash index.", COLORS["muted"], "body", 760)
    card(d, (1130, 285, 1550, 760), "Recommended Actions")
    table_rows(d, 1155, 350, 360, ["Review Weak Topics", "Retake Quiz", "Generate New Quiz", "Save Result"])
    return img


def generate_visual():
    img, d = shell("Generate Visual", "Library")
    content_title(d, "Generate Visual", "Back to Reader")
    card(d, (224, 155, 500, 760), "Generation Setup")
    table_rows(d, 250, 220, 220, ["Type: Concept map", "Context: Chapter 5", "Include references", "Simple diagram"])
    button(d, (250, 600, 450, 650), "Generate", primary=True)
    card(d, (530, 155, 1160, 760), "Generated Visual Preview")
    diagram(d, (580, 245, 1110, 560))
    d.text((580, 595), "Grounding confidence: 94%", fill=COLORS["muted"], font=F["body"])
    button(d, (580, 650, 730, 700), "Save", primary=True)
    button(d, (750, 650, 940, 700), "Regenerate")
    card(d, (1190, 155, 1550, 760), "Source Context")
    table_rows(d, 1215, 220, 300, ["Page 124", "Page 128", "Page 132"])
    return img


def context_scope():
    img, d = shell("Context Scope", "Library")
    content_title(d, "AI Context Scope Selection", "Reset")
    card(d, (224, 155, 1120, 760), "Choose AI Context")
    opts = ["Selected Text", "Current Page", "Page Range", "Current Chapter", "Full Book", "Custom Topics"]
    for i, opt in enumerate(opts):
        x = 255 + (i % 3)*275
        y = 230 + (i // 3)*170
        panel(d, (x, y, x+245, y+125), opt)
        text(d, (x+18, y+58), "Use this content as AI grounding.", COLORS["muted"], "small", 200)
    card(d, (1150, 155, 1550, 760), "Scope Preview")
    text(d, (1180, 225), "Pages 119-148, Chapter 5: Hash Tables. Includes 8 detected topics, 4 diagrams, and 2 tables.", COLORS["muted"], "body", 320)
    button(d, (1180, 595, 1515, 645), "Use This Scope", primary=True)
    return img


def notifications():
    img, d = shell("Notifications", "Notifications")
    content_title(d, "Notifications", "Mark all read")
    card(d, (224, 155, 940, 760), "Recent Notifications")
    table_rows(d, 250, 220, 640, ["Textbook processing completed | Today 10:24", "Quiz result saved | Today 09:18", "Summary generated | Yesterday", "New extracted visuals available | Yesterday", "Study reminder: Hash Tables | May 22"])
    card(d, (970, 155, 1270, 760), "Selected Notification")
    panel(d, (995, 225, 1245, 350), "Success", "#ecfdf5")
    text(d, (1015, 278), "Data Structures and Algorithms is ready.", COLORS["muted"], "body", 210)
    button(d, (995, 420, 1245, 470), "Open Book", primary=True)
    card(d, (1300, 155, 1550, 760), "Preferences")
    table_rows(d, 1325, 220, 190, ["Processing alerts", "AI activity", "Study reminders", "System updates"])
    return img


def settings():
    img, d = shell("Settings", "Settings")
    content_title(d, "Settings", "Save Changes")
    card(d, (224, 155, 470, 760), "Categories")
    table_rows(d, 250, 220, 190, ["General", "Reader", "AI Behavior", "Notifications", "Storage", "Privacy", "Account"])
    labels = ["General", "Reader Preferences", "AI Settings", "Storage & Privacy"]
    for i, label in enumerate(labels):
        x = 500 + (i % 2)*520
        y = 155 + (i // 2)*295
        card(d, (x, y, x+490, y+260), label)
        table_rows(d, x+25, y+70, 430, ["Default: Dashboard", "Theme: Light", "Show sources", "Keep data local"])
    return img


def empty_states():
    img, d = shell("Empty States", "Dashboard")
    content_title(d, "Empty States", "Refresh")
    states = ["No Textbooks", "No Search Results", "No Notifications", "No Quiz History", "No Notes", "No Extracted Visuals"]
    for i, state in enumerate(states):
        x = 224 + (i % 3)*435
        y = 160 + (i // 3)*285
        card(d, (x, y, x+395, y+245))
        d.ellipse((x+160, y+45, x+235, y+120), fill=COLORS["blue2"], outline=COLORS["border"])
        d.text((x+80, y+140), state, fill=COLORS["text"], font=F["section"])
        d.text((x+75, y+178), "There is nothing to show yet.", fill=COLORS["muted"], font=F["small"])
        button(d, (x+105, y+198, x+285, y+232), "Create", primary=True)
    return img


def recent_books():
    img, d = shell("Recent Books", "Recent Books")
    content_title(d, "Recent Books", "Last 7 days")
    card(d, (224, 155, 1120, 760), "Recent Books")
    table_rows(d, 250, 220, 820, ["Data Structures and Algorithms | Page 124 | Today", "Computer Networks | Page 88 | Yesterday", "Database Systems | Page 210 | May 21", "Software Engineering | Page 61 | May 20", "Discrete Mathematics | Page 32 | May 19"])
    card(d, (1150, 155, 1550, 760), "Continue Studying")
    rounded(d, (1260, 230, 1410, 420), COLORS["blue2"], "#abc3e8", 12)
    d.text((1180, 455), "Chapter 5: Hash Tables", fill=COLORS["text"], font=F["section"])
    progress_bar(d, (1180, 510, 1515, 528), .64)
    button(d, (1180, 570, 1515, 620), "Continue", primary=True)
    return img


def dropdown():
    img = dashboard("Dashboard")
    d = ImageDraw.Draw(img)
    card(d, (1260, 76, 1550, 430), "Mohammad Owenieh")
    d.text((1285, 138), "mohammad.student", fill=COLORS["muted"], font=F["small"])
    table_rows(d, 1285, 180, 240, ["View Profile", "Account Settings", "Study Preferences", "Notifications", "Help & About", "Logout"])
    return img


def render(slug):
    return {
        "startup_loading": startup,
        "login": lambda: auth("login"),
        "register": lambda: auth("register"),
        "password_reset": lambda: auth("password_reset"),
        "profile_account_settings": lambda: profile_screen(),
        "dashboard": lambda: dashboard("Dashboard"),
        "upload_textbook": upload,
        "processing_progress": lambda: processing(False),
        "processing_failed": lambda: processing(True),
        "book_details_continue_study": details,
        "main_pdf_reader": lambda: reader(False),
        "auto_generated_index": index,
        "text_selection_context_menu": lambda: reader(True),
        "search_inside_book": search_inside,
        "image_diagram_table_viewer": visual_viewer,
        "ai_explain": lambda: ai("Explain"),
        "ai_ask_chat": lambda: ai("Ask Chat"),
        "ai_summarize": lambda: ai("Summarize"),
        "quiz_generation_setup": quiz_setup,
        "quiz_taking": quiz_taking,
        "quiz_results_grading": quiz_results,
        "generate_visual": generate_visual,
        "ai_context_scope_selection": context_scope,
        "notifications_panel": notifications,
        "settings": settings,
        "empty_states": empty_states,
        "library": lambda: dashboard("Library"),
        "recent_books": recent_books,
        "dropdown_menu": dropdown,
    }[slug]()


def profile_screen():
    img, d = shell("Profile & Account", "Settings")
    content_title(d, "Profile / Account Settings", "Save Changes")
    card(d, (224, 155, 850, 380), "Account Information")
    field(d, (255, 225, 800, 275), "Mohammad Owenieh")
    field(d, (255, 295, 800, 345), "mohammad.student")
    card(d, (224, 410, 850, 720), "Change Password")
    field(d, (255, 480, 800, 530), "Current password")
    field(d, (255, 550, 800, 600), "New password")
    field(d, (255, 620, 800, 670), "Confirm password")
    card(d, (880, 155, 1550, 720), "Study Preferences")
    table_rows(d, 910, 225, 580, ["Default summary style: Detailed revision notes", "Preferred quiz difficulty: Medium", "☑ Show page references", "☑ Save AI activity", "☑ Auto-open last textbook"])
    return img


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    refs = sorted(REF_DIR.glob("*.png"))
    manifest = []
    for path in refs:
        match = re.match(r"(\d+)_(.*)\.png$", path.name)
        number = int(match.group(1))
        slug = match.group(2)
        title = slug.replace("_", " ").title().replace("Ai ", "AI ").replace("Pdf", "PDF")
        image = render(slug)
        output = OUT_DIR / path.name
        image.save(output)
        manifest.append({
            "screen_number": number,
            "screen_name": title,
            "source_wireframe_path": str(path),
            "screenshot_output_path": str(output),
            "status": "exported",
            "dimensions": f"{WIDTH}x{HEIGHT}",
            "note": "High-fidelity prototype UI rendered from Bookr screen spec; not a wireframe background."
        })
    MANIFEST.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Exported {len(manifest)} screenshots to {OUT_DIR}")
    print(f"Wrote manifest {MANIFEST}")


if __name__ == "__main__":
    main()
