# D&M Recycling — Brand Style Guide v1.0

**Business:** D&M Recycling — Mobile Scrap Metal Collection, Ireland
**Prepared:** March 2026
**Purpose:** Print flyer, digital ads, landing page, social media

---

## 1. Colour Palette

### 1.1 Background Colours

| Name | Hex | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| Industrial Black | `#0D0D0D` | 13, 13, 13 | C:0 M:0 Y:0 K:95 | Primary background |
| Dark Charcoal | `#161616` | 22, 22, 22 | C:0 M:0 Y:0 K:91 | Section panels, phone section |
| Deep Black | `#080808` | 8, 8, 8 | C:0 M:0 Y:0 K:97 | Footer, darkest accents |

### 1.2 Gold / Amber Accents

| Name | Hex | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| Trade Gold | `#C8922A` | 200, 146, 42 | C:0 M:27 Y:79 K:22 | Primary brand accent, borders, bullets, labels |
| Gold Light | `#E8B84B` | 232, 184, 75 | C:0 M:21 Y:68 K:9 | Gradient highlights, tagline band centre |
| Gold Pale | `#F5D98A` | 245, 217, 138 | C:0 M:11 Y:44 K:4 | Metallic sheen peak in gradients |
| Gold Dark | `#A0701A` | 160, 112, 26 | C:0 M:30 Y:84 K:37 | Gradient shadow ends, depth |

> **Metallic gold gradient (CSS):**
> `linear-gradient(135deg, #A0701A 0%, #C8922A 20%, #E8B84B 45%, #F5D98A 58%, #E8B84B 70%, #C8922A 85%, #A0701A 100%)`

### 1.3 Green Highlight

| Name | Hex | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| Price Green | `#22C55E` | 34, 197, 94 | C:83 M:0 Y:52 K:23 | "Top Prices" callout, CTA bar |
| Green Mid | `#16A34A` | 22, 163, 74 | C:87 M:0 Y:55 K:36 | CTA gradient body |
| Green Deep | `#15803D` | 21, 128, 61 | C:84 M:0 Y:52 K:50 | CTA gradient edges |

### 1.4 Text Colours

| Name | Hex | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| White | `#FFFFFF` | 255, 255, 255 | C:0 M:0 Y:0 K:0 | Primary text, phone numbers, headlines |
| Mid Grey | `#CCCCCC` | 204, 204, 204 | C:0 M:0 Y:0 K:20 | Body copy on dark |
| Dim Grey | `#888888` | 136, 136, 136 | C:0 M:0 Y:0 K:47 | Section labels, "We Accept" header |
| Dark Grey | `#777777` | 119, 119, 119 | C:0 M:0 Y:0 K:53 | Footer text |

---

## 2. Typography

### 2.1 Typefaces

#### Display — Bebas Neue
- **Source:** Google Fonts (free, SIL OFL licence)
- **Weights:** Regular (400) — all-caps by design
- **Usage:** Business name "D&M", large phone numbers
- **Character:** Ultra-impactful industrial condensed all-caps. Standard in construction, automotive, and trade branding. Maximum punch at large sizes.
- **CDN:** `https://fonts.googleapis.com/css2?family=Bebas+Neue`

#### Sub-display — Barlow Condensed
- **Source:** Google Fonts (free, SIL OFL licence)
- **Weights used:** 600, 700, 800, 900
- **Usage:** "RECYCLING" subtitle, tagline, service bullets, CTA text, section labels
- **Character:** Industrial condensed, versatile, highly legible at all sizes. Pairs seamlessly with Bebas Neue.
- **CDN:** `https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;600;700;800;900`

#### Body — Barlow
- **Source:** Google Fonts (free, SIL OFL licence)
- **Weights used:** 400, 500, 600
- **Usage:** Body copy, metadata, footer text, small labels
- **Character:** Regular-width companion to Barlow Condensed. Coherent design system across all type.
- **CDN:** `https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600`

### 2.2 Type Scale (A5 Flyer)

| Element | Font | Weight | Size | Case |
|---------|------|--------|------|------|
| Brand name "D&M" | Bebas Neue | 400 | 26mm | All-caps (native) |
| "RECYCLING" subtitle | Barlow Condensed | 700 | 7mm | Upper |
| Tagline band | Barlow Condensed | 900 | 5.3mm | Upper |
| Service bullets | Barlow Condensed | 800 | 5.3mm | Upper |
| Phone numbers | Bebas Neue | 400 | 9mm | All-caps (native) |
| CTA text | Barlow Condensed | 900 | 5.3mm | Upper |
| Section labels ("Call Us Today") | Barlow Condensed | 600 | 2.8–3mm | Upper |
| Metal tags | Barlow Condensed | 700 | 3mm | Upper |
| Footer text | Barlow | 500 | 2.9mm | Upper |
| Eyebrow text | Barlow Condensed | 600 | 2.9mm | Upper |

---

## 3. Logo Concept Notes

### 3.1 Current Treatment (Flyer v1)
Pure typographic identity: "D&M" set in Bebas Neue with a multi-stop metallic gold gradient, "RECYCLING" set in Barlow Condensed 700 tracked out at 8px letter-spacing, in white. No icon.

This works well for Phase 1 — simple, confident, instantly readable.

### 3.2 Recommended Development (Phase 2)

**Option A — Angular Shard Mark**
A forward-leaning parallelogram or chevron in gold. Evokes both a recycling arrow and a sharp-cut metal edge. Clean enough for a favicon (16×16), scalable to signage.

```
  /▮/  + D&M RECYCLING
```

**Option B — Scales Mark**
Minimal balance scales silhouette in gold. References honest weighing (D&M's key differentiator — weighed on the spot). Simple two-line geometry. Works at small sizes.

**Option C — Letter Monogram**
Interlocked "D" and "M" with a diagonal slash. Adaptable for embossing on paperwork, embroidery on workwear.

**Avoid:** Generic recycling arrows (∞ ubiquitous), literal copper pipe/cable imagery (too clipart), drop shadows on main logo.

### 3.3 Colour Variants

| Variant | Background | Mark colour | Use case |
|---------|-----------|-------------|----------|
| Primary Dark | `#0D0D0D` | Gold gradient | Digital, dark-bg print, social |
| Light / Reversed | `#FFFFFF` | `#C8922A` solid | Letterhead, light backgrounds |
| Mono Dark | Any dark | `#FFFFFF` | Embroidery, B&W print |
| Foil/Emboss | Any | Gold metallic | Business cards, signage |

---

## 4. Print Specifications

### 4.1 Flyer Format
| Spec | Value |
|------|-------|
| Format | A5 Portrait |
| Finished size | 148mm × 210mm |
| Bleed (recommended) | +3mm all sides → 154mm × 216mm |
| Safe zone | 5mm inside trim edge |
| Colour mode (print file) | CMYK |
| Resolution | 300 DPI minimum |
| File format (to printer) | PDF/X-1a or PDF/X-4 |

### 4.2 CMYK Colour Values

| Colour | Hex | C | M | Y | K | Notes |
|--------|-----|---|---|---|---|-------|
| Industrial Black | `#0D0D0D` | 0 | 0 | 0 | 95 | Use rich black for large areas: C:60 M:40 Y:40 K:100 |
| Trade Gold | `#C8922A` | 0 | 27 | 79 | 22 | Proof before press — gold varies by output |
| Gold Light | `#E8B84B` | 0 | 21 | 68 | 9 | — |
| Gold Pale | `#F5D98A` | 0 | 11 | 44 | 4 | — |
| Gold Dark | `#A0701A` | 0 | 30 | 84 | 37 | — |
| Price Green | `#22C55E` | 83 | 0 | 52 | 23 | — |
| Green Mid | `#16A34A` | 87 | 0 | 55 | 36 | — |
| Pure White | `#FFFFFF` | 0 | 0 | 0 | 0 | — |
| Dim Grey | `#888888` | 0 | 0 | 0 | 47 | — |

> **Rich Black note:** For solid dark backgrounds in print, use `C:60 M:40 Y:40 K:100` (rich black) instead of `K:95` only — it produces a deeper, more solid result on press. Avoid on small text (causes mis-registration blur).

### 4.3 Pantone Spot Colour Alternatives

| Colour | Pantone | Notes |
|--------|---------|-------|
| Gold accent | **Pantone 871 C** (Metallic) | Best result — true metallic gold, can't be matched by CMYK |
| Gold (process only) | Pantone 131 C | Warm yellow-gold, no metallic effect |
| Price Green | Pantone 354 C | Vivid emerald green |
| Background | Pantone Black 7 C | Rich warm black |

> **Recommendation:** If budget allows, print as 2-colour (Pantone 871 C gold + Pantone 354 C green) on black stock. This will look dramatically better than 4-colour CMYK for this design.

### 4.4 Paper Stock Recommendations

| Grade | Spec | Notes |
|-------|------|-------|
| Standard | 170gsm silk/gloss coated | Good dark reproduction, vivid colours |
| Recommended | 350gsm silk laminated (matt) | Professional, durable, trade-appropriate feel |
| Premium | 400gsm + soft-touch laminate | Luxury feel — reserved for contractor packs |
| Avoid | Uncoated stock | Dark backgrounds absorb ink and appear muddy |

---

## 5. Tone of Voice

### 5.1 Principles
- **Direct:** "We come to you" not "we offer a collection service"
- **Trade-friendly:** Speak like a plumber or builder expects to be spoken to — no corporate jargon
- **Transparent:** The weighing-on-the-spot message is the biggest differentiator — lean into it
- **Local:** "Serving all areas" — community-rooted, not corporate chain

### 5.2 Copy Rules
- Lead with the benefit, not the feature
- Cash = instant = no invoicing — say this explicitly
- Use trade shorthand: "copper/brass" not "non-ferrous metals"
- Phone numbers always formatted: `087 152 7051` (spaced, not run together)
- Never use "etc." — always be specific about what you collect

### 5.3 What to Avoid
- Corporate language ("solutions", "utilise", "leverage")
- Filler phrases ("we are pleased to offer...")
- Vague claims ("best prices") — use specific differentiators ("weighed on the spot, cash paid immediately")

---

## 6. Design System Notes

### 6.1 Core Visual Language
- **Dark backgrounds, metallic accents:** Industrial, trustworthy, premium for the trade sector
- **Gold = value/quality**, Green = action/money — consistent colour semantics
- **Condensed typography:** Confident, space-efficient, legible at distance (important for van signage)
- **Diamond bullet / angular geometry:** Echoes cut metal — subtle but coherent

### 6.2 Do/Don't

| Do | Don't |
|----|-------|
| Gold gradients (multi-stop, natural-looking) | Flat yellow |
| Bebas Neue for impact headings | Comic Sans, Arial, system fonts |
| Condensed type in uppercase | Lowercase service names |
| Single green highlight (Price Green only) | Multiple competing accent colours |
| Generous letter-spacing on small caps | Cramped text on dark backgrounds |
| Dark background with light text | Reversed (light bg) for print flyer |

---

*Style Guide v1.0 — D&M Recycling — March 2026*
*Designed by Codio/KJ using Caveman pipeline*
