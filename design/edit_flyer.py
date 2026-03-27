"""
Edit flyer-final.png:
- Add green (#a3c585) background behind contact section (bottom ~28%)
- Update Martin's number from 085 142 7445 to 085 109 6456
"""

from PIL import Image, ImageDraw, ImageFont
import os

SRC = "/Users/kjd/01-projects/DARREN-001-dm-recycling/design/flyer-final.png"
DST = "/Users/kjd/01-projects/DARREN-001-dm-recycling/design/flyer-final-green.png"

GREEN_BG = (163, 197, 133)   # #a3c585
WHITE    = (255, 255, 255)
DARK     = (20,  20,  20)
BLACK    = (0,   0,   0)

img = Image.open(SRC).convert("RGB")
W, H = img.size
print(f"Image: {W}x{H}")

draw = ImageDraw.Draw(img)

# ── Contact section: bottom 28% of the image ──────────────────────────────
# Looking at the flyer, the "CALL NOW FOR A FREE QUOTE" section starts around
# y=870 (≈70.6% down) and goes to the bottom.
# We'll cover from y=865 to H with the green band.
BAND_TOP = int(H * 0.785)   # ≈ 967px

# Fill solid green rectangle (no rounded corners to ensure full coverage)
draw.rectangle([(0, BAND_TOP), (W, H)], fill=GREEN_BG)

# ── Find fonts ─────────────────────────────────────────────────────────────
def find_font(size, bold=False):
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial Bold.ttf" if bold else "/Library/Fonts/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/SFNSDisplay.ttf",
        "/System/Library/Fonts/SFNS.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    # fallback
    return ImageFont.load_default()

font_cta_large = find_font(52, bold=True)   # "CALL NOW FOR A FREE QUOTE"
font_name      = find_font(34, bold=True)   # "Darren:" / "Martin:"
font_number    = find_font(46, bold=False)  # phone numbers
font_footer    = find_font(28, bold=False)  # serving area

# ── Layout constants ───────────────────────────────────────────────────────
cx = W // 2          # horizontal center
y  = BAND_TOP + 18   # start writing from here

def draw_centered(text, font, y_pos, color=DARK):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) // 2, y_pos), text, font=font, fill=color)
    return bbox[3] - bbox[1]  # return line height

# ── CTA header ─────────────────────────────────────────────────────────────
h = draw_centered("CALL NOW FOR A FREE QUOTE", font_cta_large, y, DARK)
y += h + 22

# ── Phone numbers side by side ─────────────────────────────────────────────
# Darren on left, Martin on right
col_left_cx  = W // 4
col_right_cx = 3 * W // 4

def draw_phone_card(name, number, col_cx, y_top):
    # Name label
    nb = draw.textbbox((0, 0), name, font=font_name)
    nw = nb[2] - nb[0]
    nh = nb[3] - nb[1]
    draw.text((col_cx - nw // 2, y_top), name, font=font_name, fill=DARK)
    y2 = y_top + nh + 6
    # Number
    pb = draw.textbbox((0, 0), number, font=font_number)
    pw = pb[2] - pb[0]
    ph = pb[3] - pb[1]
    draw.text((col_cx - pw // 2, y2), number, font=font_number, fill=DARK)
    return y2 + ph  # return bottom of this card

bottom_darren = draw_phone_card("Darren:", "087 152 7051", col_left_cx,  y)
bottom_martin = draw_phone_card("Martin:", "085 109 6456", col_right_cx, y)

# Vertical divider between the two
div_top    = y - 4
div_bottom = max(bottom_darren, bottom_martin) + 4
draw.line([(cx, div_top), (cx, div_bottom)], fill=DARK, width=2)

y = max(bottom_darren, bottom_martin) + 20

# ── Footer ─────────────────────────────────────────────────────────────────
draw_centered("Serving Tipperary and All Surrounding Areas", font_footer, y, DARK)

# ── Save ───────────────────────────────────────────────────────────────────
img.save(DST, "PNG")
print(f"Saved → {DST}")
