# D&M Recycling — Brand Style Guide + Photoshop Setup
**Version 1.0 — March 2026**
**For use by:** Anyone creating print or digital materials for D&M Recycling

---

## 1. Brand Colours

Two colour palettes are in use — the **Flyer Palette** (canonical print palette) and the **Website Palette** (digital). Use the Flyer Palette for all print work. The website palette is for screen only.

### 1.1 Flyer Palette — Canonical Print Colours

These are the primary brand colours extracted from `design/flyer.html`.

#### Backgrounds

| Swatch | Name | Hex | CMYK | Usage |
|--------|------|-----|------|-------|
| | Industrial Black | `#0D0D0D` | C:0 M:0 Y:0 K:95 | Primary background |
| | Dark Charcoal | `#161616` | C:0 M:0 Y:0 K:91 | Section panels, phone section |
| | Deep Black | `#080808` | C:0 M:0 Y:0 K:97 | Footer, deepest areas |

> **Rich Black for print:** For large solid dark areas, use `C:60 M:40 Y:40 K:100` (rich black) instead of K:95 only. Produces a deeper, more solid result on press. Do NOT use rich black on small text — causes mis-registration blur.

#### Gold / Amber — Primary Brand Accent

| Swatch | Name | Hex | CMYK | Usage |
|--------|------|-----|------|-------|
| | Trade Gold | `#C8922A` | C:0 M:27 Y:79 K:22 | Primary accent, borders, bullets, labels |
| | Gold Light | `#E8B84B` | C:0 M:21 Y:68 K:9 | Gradient highlights, tagline band |
| | Gold Pale | `#F5D98A` | C:0 M:11 Y:44 K:4 | Metallic sheen peak in gradients |
| | Gold Dark | `#A0701A` | C:0 M:30 Y:84 K:37 | Gradient shadow ends, depth |

**Metallic Gold Gradient (left to right or 135deg diagonal):**
`#A0701A → #C8922A → #E8B84B → #F5D98A → #E8B84B → #C8922A → #A0701A`

In Photoshop gradient editor, set stops at: 0%, 20%, 45%, 58%, 70%, 85%, 100%.

#### Green — Action / CTA

| Swatch | Name | Hex | CMYK | Usage |
|--------|------|-----|------|-------|
| | Price Green | `#22C55E` | C:83 M:0 Y:52 K:23 | CTA bar, "Top Prices" callout |
| | Green Mid | `#16A34A` | C:87 M:0 Y:55 K:36 | CTA gradient body |
| | Green Deep | `#15803D` | C:84 M:0 Y:52 K:50 | CTA gradient edges |

#### Text

| Swatch | Name | Hex | CMYK | Usage |
|--------|------|-----|------|-------|
| | White | `#FFFFFF` | C:0 M:0 Y:0 K:0 | Primary text, phone numbers, headlines |
| | Mid Grey | `#CCCCCC` | C:0 M:0 Y:0 K:20 | Body copy on dark |
| | Dim Grey | `#888888` | C:0 M:0 Y:0 K:47 | Section labels |
| | Dark Grey | `#777777` | C:0 M:0 Y:0 K:53 | Footer text |

### 1.2 Website Palette — Digital Screen Only

Extracted from `site/index.html` CSS variables. Use for digital ads, social media, screen mockups only. Do not use for print files.

| Name | Hex | CSS Variable | Usage |
|------|-----|-------------|-------|
| Near Black | `#131313` | `--bg` | Page background |
| Surface Low | `#171717` | `--surface-low` | Alt section background |
| Surface | `#1c1c1c` | `--surface` | Cards, step blocks |
| Surface High | `#212121` | `--surface-high` | Input fields, chips |
| Surface Top | `#2a2a2a` | `--surface-top` | Borders, dividers |
| Copper Light | `#ffb692` | `--copper-light` | Headings, hover states |
| Copper Dark | `#de7337` | `--copper-dark` | Gradient end, CTAs |
| Green | `#7ddc7a` | `--green` | CTA buttons |
| Green Hover | `#5fc95c` | `--green-hover` | Button hover |
| Text | `#e8d5c4` | `--text` | Body text (cream/off-white) |
| Text Muted | `#a89080` | `--text-muted` | Secondary text |
| Text Dim | `#6b5a50` | `--text-dim` | Placeholders, faint text |

### 1.3 Pantone Spot Colour Alternatives (Premium Print)

| Colour | Pantone | Notes |
|--------|---------|-------|
| Gold accent | **Pantone 871 C** (Metallic) | Best result — true metallic gold, cannot be matched by CMYK |
| Gold (process only) | Pantone 131 C | Warm yellow-gold, no metallic effect |
| Price Green | Pantone 354 C | Vivid emerald green |
| Background | Pantone Black 7 C | Rich warm black |

> If budget allows, print as 2-colour spot (Pantone 871 C + black stock) for business cards. The metallic gold effect is dramatically better than CMYK.

---

## 2. Fonts

### 2.1 Brand Typefaces

The brand uses a three-font system. All are free Google Fonts with commercial print licences (SIL OFL).

#### Font 1 — Bebas Neue (Display / Impact)

- **Role:** Business name "D&M", large phone numbers
- **Weight:** Regular 400 (all-caps by design — the font only comes in one weight)
- **Character:** Ultra-condensed industrial all-caps. Maximum visual impact at large sizes. Standard in trade, automotive, construction branding.
- **Google Fonts:** https://fonts.google.com/specimen/Bebas+Neue
- **Direct download:** https://fonts.googleapis.com/css2?family=Bebas+Neue

#### Font 2 — Barlow Condensed (Sub-display / Labels / CTA)

- **Role:** "RECYCLING" subtitle, taglines, service bullet text, CTA bars, section labels, metal tags
- **Weights used:** 600, 700, 800, 900
- **Character:** Industrial condensed, highly versatile and legible. Pairs perfectly with Bebas Neue.
- **Google Fonts:** https://fonts.google.com/specimen/Barlow+Condensed
- **Direct download:** https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;600;700;800;900

#### Font 3 — Barlow (Body)

- **Role:** Small body copy, footer text, metadata
- **Weights used:** 400, 500, 600
- **Google Fonts:** https://fonts.google.com/specimen/Barlow
- **Direct download:** https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600

> The website uses different fonts (Space Grotesk, Manrope, Inter) for the digital experience. Do not use these for print materials.

### 2.2 Installing Fonts in Photoshop (macOS)

1. Download the font family from Google Fonts (click "Download family" button — saves a ZIP)
2. Unzip the file
3. Select all `.ttf` or `.otf` files
4. Double-click → "Install Font" (installs to system Font Book)
5. Restart Photoshop if it was already open
6. Fonts appear in the font picker immediately

**All three fonts to install:**
- Bebas Neue (single file — BebасNeue-Regular.ttf)
- Barlow Condensed (install all weights: 400, 600, 700, 800, 900)
- Barlow (install all weights: 400, 500, 600)

### 2.3 Photoshop Font Alternatives (If Google Fonts Not Available)

If the exact fonts cannot be installed, these Photoshop built-in alternatives are acceptable:

| Brand Font | Photoshop Alternative | Notes |
|-----------|----------------------|-------|
| Bebas Neue | **Impact** | Built-in, similar all-caps condensed — not as refined but serviceable |
| Barlow Condensed | **Arial Narrow Bold** | Wider than ideal; use at tighter tracking (-20 to -40) |
| Barlow | **Arial** | Standard fallback for body copy |

> Always prefer the actual brand fonts. The alternatives are emergency backups only.

### 2.4 Type Scale Reference

| Element | Font | Weight | Size (A5 flyer) | Case |
|---------|------|--------|-----------------|------|
| Brand name "D&M" | Bebas Neue | Regular | 100–130pt | All-caps |
| "RECYCLING" subtitle | Barlow Condensed | Bold 700 | 28pt | Uppercase |
| Tagline / CTA text | Barlow Condensed | Black 900 | 21pt | Uppercase |
| Service bullet text | Barlow Condensed | ExtraBold 800 | 21pt | Uppercase |
| Phone numbers | Bebas Neue | Regular | 36pt | All-caps |
| Section labels | Barlow Condensed | SemiBold 600 | 11pt | Uppercase |
| Metal tags / chips | Barlow Condensed | Bold 700 | 12pt | Uppercase |
| Body copy / footer | Barlow | Medium 500 | 11pt | Uppercase |

---

## 3. Photoshop Document Setup

### 3.1 Business Card

| Setting | Value |
|---------|-------|
| Width | 91mm (85mm + 3mm bleed each side) |
| Height | 55mm (standard landscape card) |
| Resolution | 300 PPI |
| Colour Mode | CMYK |
| Bit Depth | 8-bit |
| Background | Custom — fill `#0D0D0D` |
| Bleed guides | 3mm from each edge |
| Safe zone guides | 5mm from trim edge (8mm from document edge) |

**New Document steps:**
1. File > New
2. Width: 91mm / Height: 55mm
3. Resolution: 300 Pixels/Inch
4. Colour Mode: CMYK Color / 8-bit
5. Background Contents: Custom → pick `#0D0D0D`
6. Create guides: View > New Guide Layout → set 3mm margins (bleed) + 5mm margins (safe zone) in two passes

### 3.2 A5 Flyer

| Setting | Value |
|---------|-------|
| Width | 154mm (148mm + 3mm bleed each side) |
| Height | 216mm (210mm + 3mm bleed each side) |
| Resolution | 300 PPI |
| Colour Mode | CMYK |
| Bit Depth | 8-bit |
| Background | Custom — fill `#0D0D0D` |

### 3.3 A4 Flyer

| Setting | Value |
|---------|-------|
| Width | 216mm (210mm + 3mm bleed each side) |
| Height | 303mm (297mm + 3mm bleed each side) |
| Resolution | 300 PPI |
| Colour Mode | CMYK |
| Bit Depth | 8-bit |
| Background | Custom — fill `#0D0D0D` |

### 3.4 Setting Up Guides (All Formats)

After creating the document:
1. View > New Guide Layout
2. Set all four margin fields to `3mm` — these are your **bleed indicators**
3. Add a second guide layout with all four fields at `8mm` (3mm bleed + 5mm safe zone) — this is your **safe zone**
4. Or use: View > New Guide... and add guides manually at:
   - Bleed: 3mm, width-3mm, 3mm, height-3mm
   - Safe: 8mm, width-8mm, 8mm, height-8mm

### 3.5 Swatches Setup

Add the brand colours to your Photoshop swatches panel:
1. Window > Swatches
2. Click the three-line menu > New Swatch Preset
3. Add each hex colour and name it (e.g. "DM Trade Gold")

**Swatches to add:**
```
#0D0D0D  — DM Industrial Black
#161616  — DM Dark Charcoal
#C8922A  — DM Trade Gold
#E8B84B  — DM Gold Light
#F5D98A  — DM Gold Pale
#A0701A  — DM Gold Dark
#22C55E  — DM Price Green
#16A34A  — DM Green Mid
#15803D  — DM Green Deep
#FFFFFF  — DM White
#CCCCCC  — DM Mid Grey
#888888  — DM Dim Grey
```

### 3.6 Colour Settings

Ensure correct colour management:
- Edit > Colour Settings
- Settings: Europe Prepress 3 (or "North America Prepress 2")
- Working Space > CMYK: Coated FOGRA39 (or SWOP v2 for US printers)
- Ask your printer which ICC profile they use — set it here

### 3.7 File Formats

| Purpose | Format | Settings |
|---------|--------|---------|
| To printer | PDF | Save As > Photoshop PDF > PDF/X-1a:2001 standard |
| Editable master | PSD | Keep all layers, save as .psd |
| Web/social preview | JPEG or PNG | File > Export > Export As → sRGB, 72-96 DPI |
| Proof preview | JPEG | Flatten + Export, 150 DPI |

**PDF export for print:**
1. File > Save As > Photoshop PDF
2. Standard: PDF/X-1a:2001
3. Compatibility: Acrobat 4 (PDF 1.3) — ensures all fonts are embedded
4. Tick: "Include Bleed" (if not already included in document size)
5. Do NOT tick: "Layers" or "Preserve Photoshop Editing Capabilities"

---

## 4. Logo Files

Available logo assets in `assets/`:

| File | Description | Best Use |
|------|-------------|---------|
| `logo-v2-teal-copper.png` | Logo in teal + copper colour variant | Digital, social media |
| `logo-v3-burnt-orange.png` | Logo in burnt orange variant | Digital, warmer applications |
| `logo-v4-gold-text-only.png` | Text-only logo in gold — no icon | Primary print logo, business cards |
| `logo-transparent.png` | Logo used on website (in `site/`) | Website header |

**Note:** There is no vector (AI/EPS/SVG) logo file currently. PNG files will work for print IF used at large enough source resolution. If you see pixelation when scaling, the PNG is too small — request a vector version or recreate the type treatment in Photoshop/Illustrator using Bebas Neue + Barlow Condensed with the gold gradient.

### 4.1 Logo Usage Rules

**Minimum sizes:**
- Print: No smaller than 25mm wide
- Digital: No smaller than 100px wide

**Clear space:**
- Maintain clear space equal to the cap-height of the "D" on all four sides of the logo
- No other text, images, or design elements within this zone

**On dark backgrounds (preferred):**
- Use `logo-v4-gold-text-only.png` (gold on black) or the metallic gradient treatment
- Background must be `#0D0D0D` or darker for maximum contrast

**On light backgrounds:**
- Use `logo-v3-burnt-orange.png` or recreate the "D&M" text in `#C8922A` solid (no gradient)
- Avoid light-coloured logos on light backgrounds — insufficient contrast
- Do not use the gold gradient version on white — it appears washed out

**Never:**
- Stretch or distort the logo proportions
- Add drop shadows to the logo text
- Use on a busy photographic background without a solid dark panel behind it
- Change the font to anything other than Bebas Neue + Barlow Condensed

---

## 5. Business Card Layout Guide

### 5.1 Front Face

**Document:** 91 x 55mm, 300 DPI, CMYK, black background `#0D0D0D`

**Layout (top to bottom):**

```
[3mm bleed top]
[8mm safe zone top]

  EYEBROW — "SCRAP METAL COLLECTION · TIPPERARY"
  Font: Barlow Condensed SemiBold 600, 7pt, #C8922A, uppercase, letter-spacing +150

  D&M
  Font: Bebas Neue Regular, ~60pt, metallic gold gradient
  (Gradient: #A0701A → #E8B84B → #F5D98A → #E8B84B → #A0701A, horizontal)

  RECYCLING
  Font: Barlow Condensed Bold 700, ~16pt, #FFFFFF, letter-spacing +200, uppercase

  [thin horizontal rule — 0.3mm, gold gradient]

  TAGLINE — "WE COME TO YOU · CASH SAME DAY"
  Font: Barlow Condensed SemiBold 600, 7pt, #888888, uppercase

[8mm safe zone bottom]
[3mm bleed bottom]
```

**Accent elements:**
- Top edge: 1mm gold gradient horizontal bar (full width)
- Optional corner accent: small triangle in gold at top-right (10mm x 10mm)

### 5.2 Back Face

**Layout:**

```
[3mm bleed top]
[8mm safe zone top]

  CALL US TODAY
  Font: Barlow Condensed SemiBold 600, 8pt, #C8922A, letter-spacing +300, centered

  DARREN          |          MARTIN
  087 152 7051    |    085 109 6456
  Font: Bebas Neue, ~28pt, #FFFFFF
  Separator: 0.3mm vertical rule in gold, centered

  [thin horizontal rule — gold]

  dmrecycling.ie
  Font: Barlow Condensed Regular 400, 9pt, #888888, centered

  TIPPERARY · IRELAND
  Font: Barlow Condensed SemiBold 600, 7pt, #888888, letter-spacing +200, centered

[8mm safe zone bottom]
[3mm bleed bottom]
```

**Key principles:**
- Copper/gold on dark — never the reverse for the back face
- Phone numbers are the primary call to action — make them the largest element
- Keep it clean: max 5 lines of information
- Do not add services list to the business card — flyers cover that

### 5.3 Layer Structure (Suggested Photoshop Layers)

```
Business Card - Back.psd
├── [GROUP] Guides
│   └── (locked bleed + safe zone guide layers)
├── [GROUP] Typography
│   ├── Website URL
│   ├── Location
│   ├── Phone Numbers
│   ├── Names (Darren / Martin)
│   └── Header Label
├── [GROUP] Decorative
│   ├── Gold horizontal rule (bottom)
│   ├── Phone separator (vertical rule)
│   └── Gold horizontal rule (top)
├── [LAYER] Top Gold Bar
└── [LAYER] Background (fill #0D0D0D)
```

---

## 6. Social Media + Digital Ad Sizes (Reference)

| Format | Size (px) | Notes |
|--------|-----------|-------|
| Facebook/Instagram Post | 1080 x 1080 | Square, use website palette |
| Instagram Story / Reel | 1080 x 1920 | Vertical, phone numbers prominent |
| Facebook Cover | 851 x 315 | Landscape, text stays clear of edges |
| WhatsApp Status | 1080 x 1920 | Same as Story |
| Van signage (proof) | Scale up at 150 DPI minimum | Viewed from distance — large type only |

For digital files: use RGB colour mode, sRGB colour space, export as PNG or JPEG.

---

## 7. Print Specifications Summary

| Format | Finished Size | With Bleed | Safe Zone | DPI | Colour | Export |
|--------|--------------|------------|-----------|-----|--------|--------|
| Business Card | 85 x 55mm | 91 x 61mm | 5mm from trim | 300 | CMYK | PDF/X-1a |
| A5 Flyer | 148 x 210mm | 154 x 216mm | 5mm from trim | 300 | CMYK | PDF/X-1a |
| A4 Flyer | 210 x 297mm | 216 x 303mm | 5mm from trim | 300 | CMYK | PDF/X-1a |

**Safe zone rule:** No important content (text, phone numbers, logo) within 5mm of the trim edge. Decorative background elements can extend to the bleed edge.

---

## 8. Paper Stock Recommendations

| Grade | Spec | Use |
|-------|------|-----|
| Standard | 170gsm silk/gloss coated | General flyers, handouts |
| Recommended | 350gsm silk laminated (matt) | Business cards, trade packs |
| Premium | 400gsm + soft-touch laminate | Contractor packs, key clients |
| Avoid | Uncoated stock | Dark backgrounds absorb ink — appears muddy |

**Business cards:** Always use 350gsm minimum. Matt laminate is preferred — it feels premium and suits the dark industrial aesthetic better than gloss.

---

*D&M Recycling — Style Guide + Photoshop Setup v1.0*
*March 2026 — Prepared by Codio/KJ*
*Source assets: design/flyer.html, site/index.html, design/style-guide.md*
