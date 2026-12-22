"""Generate the pixel-art SVG cards for the GitHub profile README.

Run:  python3 make_pixel_svgs.py
Edit the CONTENT section below to update events, schools and stats.
"""
from pathlib import Path

OUT = Path(__file__).parent

# --------------------------------------------------------------------------
# CONTENT
# --------------------------------------------------------------------------
NAME = "TRINITY HOPP"
SUBTITLE = "MSC APPLIED & ENGINEERING PHYSICS @ TUM"
TAGLINE = "PHOTONICS - QUANTUM HARDWARE - PROTOTYPING"

STATS = [  # label, value
    ("CLASS", "PHOTONICS & QUANTUM HARDWARE"),
    ("LEVEL", "MSC STUDENT, TUM"),
    ("GUILD", "MUNICH QUANTUM INSTRUMENTS"),
    ("BASE", "MUNICH, GERMANY"),
    ("QUESTS", "8 HACKATHONS IN 2026"),
    ("LOOT", "1ST - 2ND - TOP 3"),
]

# (date, title, place, result, medal)  medal: gold / silver / bronze / none / star
QUESTS = [
    ("NOV 26", "PUSHQUANTUM HACKATHON", "TUM GARCHING", "2ND PLACE - ALICE & BOB CAT-QUBIT CHALLENGE", "silver"),
    ("NOV 26", "NEXTSEMI @ SEMICON EUROPA", "MESSE MUNICH", "INFINEON CHALLENGE - POST-QUANTUM CRYPTO ON A MCU", "none"),
    ("JUL 26", "QUANTUM HACKATHON", "FRAUNHOFER IOF JENA", "QKD ATTACKS + SPAD TIMESTAMP DATA", "none"),
    ("JUN 26", "AUTOCOMPLY HACKATHON", "IPAI HEILBRONN", "TOP-3 PRIZE-WINNING TEAM (500 EUR)", "bronze"),
    ("JUN 26", "HER SUMMER HACK", "HERCODE ZURICH", "TRAILABLE - SCANDIT CHALLENGE", "none"),
    ("JUN 26", "HACKXPLORE", "KARLSRUHE", "ZEISS CHALLENGE - P300 EEG DETECTION", "none"),
    ("MAY 26", "MAKERTHON LASER.REGION.AACHEN", "FH + RWTH AACHEN", "1ST PLACE - LASER-EYE SPECKLE SENSOR", "gold"),
    ("MAR 26", "QUANTUM IDEAS FACTORY", "CESQ STRASBOURG", "QISKIT + TENSOR NETWORKS", "none"),
]

# (date, title, place, topic, kind)  kind: next / school / conf / guild
SCHOOLS = [
    ("FEB 27", "QVLS WINTER SCHOOL", "HANNOVER, GERMANY", "UP NEXT - ION-TRAP QUANTUM TECHNOLOGIES", "next"),
    ("FEB 27", "ESA ACADEMY: LADYBIRD SPACECRAFT COMMS", "ESA ESEC, BELGIUM", "UP NEXT - 1 OF 30 SELECTED STUDENTS", "next"),
    ("JAN 27", "AECO HACKATHON @ BAU 2027", "TUM VENTURE LABS, MUNICH", "UP NEXT - 1 OF 100 FROM 350+", "next"),
    ("DEC 26", "IQM QUANTUM ERROR CORRECTION SCHOOL", "ONLINE", "QEC ON SUPERCONDUCTING QUBITS - CERTIFICATE", "school"),
    ("NOV 26", "FQST CONFERENCE (PUSHQUANTUM)", "TUM GARCHING", "TALKS + KEYNOTE BY PROF. I. CIRAC", "conf"),
    ("NOV 26", "ELECTRONICA + SEMICON EUROPA", "MESSE MUNICH", "FIVE DAYS AT THE TRADE FAIRS", "conf"),
    ("AUG 26", "PLAS@PAR SUMMER SCHOOL", "ROSCOFF, FRANCE", "PLASMA PHYSICS + CLUSTER SATELLITE DATA", "school"),
    ("JUL 26", "MINDLAB RESEARCH SUMMER SCHOOL", "ICFO BARCELONA", "NEUROPHOTONICS + OPTICAL TWEEZERS", "school"),
]

GUILDS = [
    ("SINCE 10/26", "PUSHQUANTUM", "TUM", "ACTIVE MEMBER - OFFERINGS DEPARTMENT", "guild"),
    ("SINCE 11/26", "DPG", "GERMAN PHYSICAL SOCIETY", "MEMBER", "guild"),
    ("SINCE 2026", "SPIE", "STUDENT CHAPTER JENA", "STUDENT MEMBER", "guild"),
    ("2026", "WURZEL MATH MAGAZINE", "JENA", "EDITORIAL TEAM", "guild"),
    ("2024 - 25", "E-FELLOWS.NET", "SCHOLARSHIP", "ONLINE SCHOLARSHIP", "guild"),
]

# --------------------------------------------------------------------------
# PALETTE
# --------------------------------------------------------------------------
BG = "#14162b"
PANEL = "#1d2040"
LINE = "#3a3f73"
TEXT = "#e8e6f0"
DIM = "#9aa0c8"
GREEN = "#7ee787"
PURPLE = "#b48cff"
RED = "#ff5a4e"
GOLD = "#ffd166"
SILVER = "#cfd6e6"
BRONZE = "#e09a5b"

# --------------------------------------------------------------------------
# 5x7 PIXEL FONT
# --------------------------------------------------------------------------
G = {
 "A": ["01110","10001","10001","11111","10001","10001","10001"],
 "B": ["11110","10001","10001","11110","10001","10001","11110"],
 "C": ["01110","10001","10000","10000","10000","10001","01110"],
 "D": ["11110","10001","10001","10001","10001","10001","11110"],
 "E": ["11111","10000","10000","11110","10000","10000","11111"],
 "F": ["11111","10000","10000","11110","10000","10000","10000"],
 "G": ["01110","10001","10000","10111","10001","10001","01111"],
 "H": ["10001","10001","10001","11111","10001","10001","10001"],
 "I": ["01110","00100","00100","00100","00100","00100","01110"],
 "J": ["00111","00010","00010","00010","00010","10010","01100"],
 "K": ["10001","10010","10100","11000","10100","10010","10001"],
 "L": ["10000","10000","10000","10000","10000","10000","11111"],
 "M": ["10001","11011","10101","10101","10001","10001","10001"],
 "N": ["10001","11001","10101","10011","10001","10001","10001"],
 "O": ["01110","10001","10001","10001","10001","10001","01110"],
 "P": ["11110","10001","10001","11110","10000","10000","10000"],
 "Q": ["01110","10001","10001","10001","10101","10010","01101"],
 "R": ["11110","10001","10001","11110","10100","10010","10001"],
 "S": ["01111","10000","10000","01110","00001","00001","11110"],
 "T": ["11111","00100","00100","00100","00100","00100","00100"],
 "U": ["10001","10001","10001","10001","10001","10001","01110"],
 "V": ["10001","10001","10001","10001","10001","01010","00100"],
 "W": ["10001","10001","10001","10101","10101","10101","01010"],
 "X": ["10001","10001","01010","00100","01010","10001","10001"],
 "Y": ["10001","10001","01010","00100","00100","00100","00100"],
 "Z": ["11111","00001","00010","00100","01000","10000","11111"],
 "0": ["01110","10001","10011","10101","11001","10001","01110"],
 "1": ["00100","01100","00100","00100","00100","00100","01110"],
 "2": ["01110","10001","00001","00010","00100","01000","11111"],
 "3": ["11110","00001","00001","01110","00001","00001","11110"],
 "4": ["00010","00110","01010","10010","11111","00010","00010"],
 "5": ["11111","10000","11110","00001","00001","10001","01110"],
 "6": ["00110","01000","10000","11110","10001","10001","01110"],
 "7": ["11111","00001","00010","00100","01000","01000","01000"],
 "8": ["01110","10001","10001","01110","10001","10001","01110"],
 "9": ["01110","10001","10001","01111","00001","00010","01100"],
 " ": ["00000"]*7,
 ".": ["00000","00000","00000","00000","00000","01100","01100"],
 ",": ["00000","00000","00000","00000","01100","00100","01000"],
 ":": ["00000","01100","01100","00000","01100","01100","00000"],
 "-": ["00000","00000","00000","11111","00000","00000","00000"],
 "+": ["00000","00100","00100","11111","00100","00100","00000"],
 "/": ["00001","00010","00010","00100","01000","01000","10000"],
 "&": ["01100","10010","10100","01000","10101","10010","01101"],
 "@": ["01110","10001","10111","10101","10111","10000","01110"],
 "(": ["00010","00100","01000","01000","01000","00100","00010"],
 ")": ["01000","00100","00010","00010","00010","00100","01000"],
 ">": ["01000","00100","00010","00001","00010","00100","01000"],
 "!": ["00100","00100","00100","00100","00100","00000","00100"],
 "?": ["01110","10001","00001","00010","00100","00000","00100"],
 "'": ["00100","00100","01000","00000","00000","00000","00000"],
 "_": ["00000","00000","00000","00000","00000","00000","11111"],
 "$": ["00100","01111","10100","01110","00101","11110","00100"],
 "=": ["00000","00000","11111","00000","11111","00000","00000"],
 "*": ["00000","10101","01110","11111","01110","10101","00000"],
}


def text(s, x, y, size=2, color=TEXT, extra=""):
    """Pixel text as one SVG path. Each glyph cell is 6x8 units of `size` px."""
    d = []
    cx = x
    for ch in s.upper():
        rows = G.get(ch, G["?"])
        for r, row in enumerate(rows):
            for c, bit in enumerate(row):
                if bit == "1":
                    d.append(f"M{cx + c*size} {y + r*size}h{size}v{size}h-{size}z")
        cx += 6 * size
    return f'<path d="{"".join(d)}" fill="{color}" {extra}/>'


def width(s, size=2):
    return len(s) * 6 * size - size


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'


def frame(w, h, title):
    """Card frame with a pixel title bar."""
    out = [rect(0, 0, w, h, BG), rect(4, 4, w - 8, h - 8, PANEL),
           rect(4, 4, w - 8, 36, LINE),
           text("> " + title, 20, 15, 2, GREEN)]
    # pixel corners
    for (cx, cy) in [(0, 0), (w - 8, 0), (0, h - 8), (w - 8, h - 8)]:
        out.append(rect(cx, cy, 8, 8, PURPLE))
    out.append(f'<rect x="{w-40}" y="15" width="10" height="14" fill="{GREEN}" class="blink"/>')
    return out


def svg(w, h, body, style=""):
    css = ("@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
           ".blink{animation:blink 1.1s steps(1) infinite}" + style)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges">'
            f'<style>{css}</style>' + "".join(body) + "</svg>")


def medal(x, y, kind):
    col = {"gold": GOLD, "silver": SILVER, "bronze": BRONZE}.get(kind)
    if col:
        return "".join([rect(x + 2, y, 4, 6, RED), rect(x + 10, y, 4, 6, RED),
                        rect(x + 2, y + 6, 12, 2, col), rect(x, y + 8, 16, 12, col),
                        rect(x + 4, y + 11, 8, 6, BG, 'opacity=".25"')])
    if kind == "star":
        return text("+", x + 1, y + 4, 2, GOLD)
    return rect(x + 5, y + 7, 6, 6, DIM)


# --------------------------------------------------------------------------
# HEADER: animated pixel lab
# --------------------------------------------------------------------------
def header():
    W, H = 840, 376
    b = [rect(0, 0, W, H, "#1b1f3a")]
    # wall stripes
    for x in range(0, W, 48):
        b.append(rect(x, 0, 4, 280, "#20254a"))
    # floor
    b.append(rect(0, 280, W, 80, "#3b2a24"))
    for x in range(0, W, 64):
        b.append(rect(x, 280, 4, 80, "#2f211c"))
    b.append(rect(0, 280, W, 4, "#55392e"))

    # window with night sky
    wx, wy, ww, wh = 36, 40, 200, 150
    b.append(rect(wx - 8, wy - 8, ww + 16, wh + 16, "#4a3a63"))
    b.append(rect(wx, wy, ww, wh, "#0b0d24"))
    stars = [(52, 58), (90, 80), (140, 52), (180, 96), (66, 120), (120, 140), (196, 150)]
    for i, (sx, sy) in enumerate(stars):
        b.append(rect(sx, sy, 4, 4, "#ffffff", f'class="tw" style="animation-delay:{i*0.37:.2f}s"'))
    moon = [(4, 0, 12), (2, 2, 16), (0, 4, 20), (0, 8, 20), (0, 12, 20), (2, 16, 16), (4, 18, 12)]
    for mx, my, mw in moon:
        b.append(rect(192 + mx, 56 + my, mw, 4 if my < 18 else 2, "#f4f1d0"))
    b.append(rect(200, 64, 4, 4, "#d9d4a8") + rect(206, 72, 6, 4, "#d9d4a8"))  # craters
    # satellite crossing the window
    sat = ('<g class="sat">' + rect(0, 6, 14, 6, "#6aa9ff") + rect(16, 3, 10, 12, "#cfd6e6")
           + rect(28, 6, 14, 6, "#6aa9ff") + rect(20, 0, 2, 3, "#cfd6e6") + "</g>")
    b.append(f'<svg x="{wx}" y="{wy}" width="{ww}" height="{wh}">{sat}</svg>')
    b.append(rect(wx + ww // 2 - 2, wy, 4, wh, "#4a3a63"))
    b.append(rect(wx, wy + wh // 2 - 2, ww, 4, "#4a3a63"))
    b.append(rect(wx - 12, wy + wh + 8, ww + 24, 8, "#5b4a76"))  # sill

    # name sign
    sx, sy = 270, 36
    sw = width(NAME, 4) + 32
    b.append(rect(sx, sy, sw, 48, "#0f1124"))
    b.append(rect(sx, sy, sw, 4, PURPLE) + rect(sx, sy + 44, sw, 4, PURPLE)
             + rect(sx, sy, 4, 48, PURPLE) + rect(sx + sw - 4, sy, 4, 48, PURPLE))
    b.append(text(NAME, sx + 16, sy + 10, 4, TEXT))

    # shelf with books + trophy
    shx, shy = 640, 120
    b.append(rect(shx, shy, 170, 8, "#6b4a34"))
    cols = ["#ff7b72", "#79c0ff", "#7ee787", "#d2a8ff", "#ffa657", "#f2cc60"]
    bx = shx + 8
    for i, c in enumerate(cols):
        h = 30 + (i * 7) % 14
        b.append(rect(bx, shy - h, 12, h, c))
        b.append(rect(bx + 2, shy - h + 6, 8, 2, "#00000033"))
        bx += 14
    # trophy (1st place)
    tx = shx + 112
    b.append(rect(tx, shy - 34, 28, 14, GOLD) + rect(tx - 6, shy - 32, 6, 8, GOLD)
             + rect(tx + 28, shy - 32, 6, 8, GOLD) + rect(tx + 10, shy - 20, 8, 8, GOLD)
             + rect(tx + 4, shy - 12, 20, 6, "#c9a227") + rect(tx + 12, shy - 30, 4, 6, "#c9a227"))
    # plant on the window sill
    px, py = wx + 150, wy + wh + 8
    b.append(rect(px, py - 22, 22, 22, "#b5653d") + rect(px + 9, py - 44, 4, 22, "#3fb950")
             + rect(px - 1, py - 40, 10, 6, "#3fb950") + rect(px + 13, py - 48, 12, 6, "#3fb950")
             + rect(px + 13, py - 34, 10, 6, "#56d364"))

    # optical table with laser + beam
    ox, oy = 470, 216
    b.append(rect(ox, oy, 340, 16, "#8b93a7") + rect(ox, oy + 16, 340, 6, "#5d6478"))
    for x in range(ox + 10, ox + 340, 16):
        b.append(rect(x, oy + 6, 3, 3, "#5d6478"))
    b.append(rect(ox + 20, oy + 16, 12, 64, "#4b5163") + rect(ox + 308, oy + 16, 12, 64, "#4b5163"))
    # laser head
    b.append(rect(ox + 16, oy - 26, 64, 26, "#2d3348") + rect(ox + 22, oy - 20, 24, 6, "#ffd166")
             + rect(ox + 80, oy - 16, 6, 8, "#555c75"))
    # beam to lens to mirror to detector
    b.append(rect(ox + 86, oy - 13, 130, 3, RED, 'class="beam"'))
    b.append(rect(ox + 140, oy - 34, 6, 40, "#9ad1ff", 'opacity=".9"'))  # lens
    b.append(rect(ox + 136, oy - 4, 14, 4, "#555c75"))
    b.append(rect(ox + 216, oy - 30, 10, 30, "#cfd6e6") + rect(ox + 214, oy - 4, 14, 4, "#555c75"))  # mirror
    b.append(rect(ox + 219, oy - 70, 3, 44, RED, 'class="beam" style="animation-delay:.2s"'))
    b.append(rect(ox + 210, oy - 86, 22, 18, "#2d3348") + rect(ox + 216, oy - 82, 10, 6, GREEN, 'class="blink"'))
    # fibre (yellow) + piezo stage nod to the thesis
    b.append(rect(ox + 250, oy - 10, 60, 10, "#5d6478") + rect(ox + 256, oy - 16, 12, 6, "#f2cc60")
             + rect(ox + 268, oy - 14, 40, 3, "#f2cc60"))

    # desk with monitor
    dx, dy = 250, 232
    b.append(rect(dx, dy, 200, 12, "#7a5236") + rect(dx + 10, dy + 12, 10, 36, "#5e3f2a")
             + rect(dx + 180, dy + 12, 10, 36, "#5e3f2a"))
    b.append(rect(dx + 40, dy - 104, 128, 92, "#2d3348") + rect(dx + 46, dy - 98, 116, 76, "#0b0d18"))
    b.append(rect(dx + 96, dy - 12, 16, 12, "#2d3348"))
    lines = [("$ PYTHON FIT.PY", GREEN), ("THETA: 83.5 URAD", TEXT), ("M2 = 1.35", TEXT),
             ("$ QISKIT RUN", GREEN), ("QBER: OK", TEXT), ("$ GIT PUSH", GREEN),
             ("LAB REPORT DONE", TEXT), ("$ PYTHON FIT.PY", GREEN), ("THETA: 83.5 URAD", TEXT),
             ("M2 = 1.35", TEXT)]
    scroll = "".join(text(t, 0, i * 12, 1, c) for i, (t, c) in enumerate(lines))
    b.append(f'<svg x="{dx + 52}" y="{dy - 92}" width="104" height="64"><g class="code">{scroll}</g></svg>')
    b.append(rect(dx + 52 + 0, dy - 30, 6, 2, GREEN, 'class="blink"'))
    # mug + lamp
    b.append(rect(dx + 172, dy - 14, 14, 14, "#e8e6f0") + rect(dx + 186, dy - 10, 4, 8, "#e8e6f0"))
    b.append(rect(dx + 6, dy - 60, 6, 60, "#555c75") + rect(dx - 4, dy - 72, 30, 14, "#ffd166"))
    # cat sleeping under table
    cx, cy = 560, 290
    b.append(rect(cx, cy, 44, 18, "#ffa657") + rect(cx + 38, cy - 8, 16, 14, "#ffa657")
             + rect(cx + 40, cy - 12, 4, 4, "#ffa657") + rect(cx + 50, cy - 12, 4, 4, "#ffa657")
             + rect(cx - 10, cy + 10, 14, 6, "#ffa657") + rect(cx + 44, cy - 2, 6, 2, BG))
    b.append(f'<g class="zz">{text("Z", cx + 60, cy - 30, 2, DIM)}</g>')

    # bottom bar
    b.append(rect(0, 316, W, 60, "#0f1124") + rect(0, 316, W, 4, PURPLE))
    b.append(text(SUBTITLE, (W - width(SUBTITLE, 2)) // 2, 328, 2, TEXT))
    b.append(text(TAGLINE, (W - width(TAGLINE, 2)) // 2, 352, 2, DIM))

    style = ("@keyframes tw{0%,100%{opacity:1}50%{opacity:.2}}.tw{animation:tw 2.4s infinite}"
             "@keyframes sat{0%{transform:translate(-50px,118px)}100%{transform:translate(220px,6px)}}"
             ".sat{animation:sat 14s linear infinite}"
             "@keyframes beam{0%,100%{opacity:1}50%{opacity:.45}}.beam{animation:beam 1.6s infinite}"
             "@keyframes code{0%{transform:translateY(0)}100%{transform:translateY(-84px)}}"
             ".code{animation:code 9s steps(7) infinite}"
             "@keyframes zz{0%{transform:translate(0,0);opacity:0}30%{opacity:1}100%{transform:translate(10px,-24px);opacity:0}}"
             ".zz{animation:zz 3s infinite}")
    return svg(W, H, b, style)


# --------------------------------------------------------------------------
# CARDS
# --------------------------------------------------------------------------
def stats_card():
    W = 840
    H = 60 + 26 * len(STATS) + 20
    b = frame(W, H, "PLAYER STATS")
    y = 58
    for label, value in STATS:
        b.append(text(label, 28, y, 2, PURPLE))
        b.append(text(value, 200, y, 2, TEXT))
        y += 26
    # small hp/xp bars on the right
    for i, (lab, frac, col) in enumerate([("HW", .9, RED), ("PY", .85, GREEN), ("QM", .7, PURPLE)]):
        yy = 60 + i * 34
        b.append(text(lab, 640, yy + 2, 2, DIM))
        b.append(rect(680, yy, 130, 16, LINE) + rect(682, yy + 2, int(126 * frac), 12, col))
    return svg(W, H, b)


def list_card(title, rows, kind):
    W = 840
    H = 56 + 60 * len(rows) + 12
    b = frame(W, H, title)
    y = 56
    for date, name, place, detail, tag in rows:
        if kind == "quest":
            b.append(medal(24, y + 4, tag))
        else:
            col = {"next": GREEN, "school": GOLD, "conf": "#79c0ff", "guild": PURPLE}[tag]
            b.append(rect(26, y + 6, 12, 12, col, 'class="blink"' if tag == "next" else ""))
        b.append(text(date, 56, y + 4, 2, DIM))
        b.append(text(name, 200, y + 4, 2, TEXT))
        hot = tag in ("gold", "silver", "bronze", "next")
        b.append(text(place, 56, y + 28, 2, PURPLE))
        b.append(text(detail, 56 + width(place, 2) + 24, y + 28, 2, GREEN if hot else DIM))
        y += 60
        b.append(rect(24, y - 10, W - 48, 2, LINE))
    return svg(W, H, b)


if __name__ == "__main__":
    (OUT / "header.svg").write_text(header())
    (OUT / "stats.svg").write_text(stats_card())
    (OUT / "quests.svg").write_text(list_card("QUEST LOG: HACKATHONS", QUESTS, "quest"))
    (OUT / "schools.svg").write_text(list_card("SCHOOLS, CONFERENCES & UP NEXT", SCHOOLS, "school"))
    (OUT / "guilds.svg").write_text(list_card("GUILDS & AWARDS", GUILDS, "school"))
    for f in ["header.svg", "stats.svg", "quests.svg", "schools.svg", "guilds.svg"]:
        print(f, (OUT / f).stat().st_size // 1024, "KB")
