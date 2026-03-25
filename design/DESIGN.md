# Design System Specification: Industrial Premium

## 1. Overview & Creative North Star
### The Creative North Star: "The Refined Foundry"
This design system rejects the "gritty" stereotypes of the industrial sector in favor of an elite, editorial experience. We are not just building a service tool; we are creating a digital vault that treats scrap metal as a high-value commodity. The "Refined Foundry" aesthetic combines the raw, heavy-duty nature of industrial metal with the precision and elegance of a luxury Swiss watch brand.

The system breaks away from standard "template" layouts through:
*   **Intentional Asymmetry:** Heavy, bold headlines balanced by significant whitespace (8.5rem+) to create a sense of scale and authority.
*   **Tonal Depth:** Replacing harsh lines with overlapping "plates" of color to mimic the layered look of stacked materials.
*   **High-Contrast Scale:** Pairing massive `display-lg` typography with tight, technical `label-sm` metadata to evoke blueprints and engineering precision.

---

## 2. Colors
Our palette is rooted in the physical properties of metal: oxidized copper, forged charcoal, and the vivid flash of safety-compliant green.

### Surface Palette & Hierarchy
*   **Background (`#131313`):** The "void." All layouts begin here. 
*   **Surface Tiers:** Use `surface_container_low` for large section blocks and `surface_container_highest` for interactive elements.
*   **The "No-Line" Rule:** 1px solid borders are strictly prohibited for defining sections. Separation must be achieved via background shifts. For example, a card using `surface_container_lowest` should sit directly on a `surface_container_low` background. 

### Accent & Signal
*   **Primary (Copper):** Use `primary` (`#ffb692`) and `primary_container` (`#de7337`) for critical branding moments. 
*   **Tertiary (Vibrant Green):** Use `tertiary` (`#7ddc7a`) exclusively for "Success" or high-priority Call-to-Actions (CTAs) that require immediate visibility against the dark background.
*   **The "Glass & Gradient" Rule:** Main CTAs should utilize a subtle linear gradient from `primary` to `primary_container` at 135 degrees. For floating navigation or overlays, use `surface_bright` at 60% opacity with a 20px backdrop-blur to create a "frosted industrial glass" effect.

---

## 3. Typography
The typography system is a study in industrial strength versus modern readability.

*   **Display & Headlines (Space Grotesk):** This typeface provides a technical, wide-set geometric feel. It should be used with tight letter-spacing (-2%) for a massive, authoritative impact.
*   **Body (Manrope):** A highly legible sans-serif that balances the "harshness" of the display face. The "warm cream white" (`on_surface`) ensures long-form reading doesn't cause eye strain against the charcoal background.
*   **Labels (Inter):** Used for micro-copy, status chips, and technical specs. It provides a "blueprint" aesthetic that reinforces the professional, trustworthy nature of the service.

---

## 4. Elevation & Depth
In this system, elevation is a matter of material thickness, not light-source height.

*   **The Layering Principle:** Depth is achieved by "stacking" the surface-container tiers. Use `surface_container_lowest` for the deepest inset elements and `surface_container_highest` for elements that should "protrude" toward the user.
*   **Ambient Shadows:** Traditional drop shadows are replaced with "Ambient Glows." If an element must float, use a shadow with a blur of `48px`, `0px` offset, and a color of `surface_container_highest` at 40% opacity. 
*   **The "Ghost Border" Fallback:** If accessibility requires a container edge, use `outline_variant` at 15% opacity. It should feel like a faint etch on metal rather than a drawn line.
*   **Industrial Glass:** Apply backdrop blurs to any element using the `surface_container` tokens when they overlap imagery or other color blocks to maintain a high-end, editorial feel.

---

## 5. Components

### Buttons
*   **Primary:** Copper gradient (`primary` to `primary_container`). Roundedness: `sm` (0.125rem) for a sharp, machined look. Text: Bold, all-caps.
*   **Secondary:** `surface_container_highest` background with `on_surface` text. No border.
*   **Tertiary (Call-out):** `tertiary` (`#7ddc7a`) background. Use for "Request Pickup" or "Instant Quote."

### Cards & Lists
*   **The "Line-Free" Constraint:** Forbid the use of divider lines. Separate list items using `spacing.4` (1.4rem) of vertical whitespace or a toggle between `surface_container_low` and `surface_container_lowest` backgrounds.
*   **Industrial Chips:** Use `secondary_container` for the background and `label-md` for typography. Use `full` (9999px) roundedness to contrast against the sharp-edged buttons.

### Input Fields
*   **Surface:** `surface_container_highest`. 
*   **Focus State:** No glowing halos. Instead, transition the `outline` token to 100% opacity and change the label color to `primary` (Copper).
*   **Error State:** Use `error` (`#ffb4ab`) only for the helper text and a thin 2px bottom-bar indicator.

### Custom Components: "The Material Ledger"
*   **Metal Grade Display:** A large, asymmetrical layout block showing current copper/aluminum prices using `display-lg` for the price and `label-sm` for the "last updated" timestamp.
*   **Route Visualizer:** A simplified, high-contrast map interface using `surface` and `outline` tokens, avoiding standard map colors.

---

## 6. Do's and Don'ts

### Do:
*   **Embrace the Dark:** Keep the majority of the UI in the `surface` and `surface_container_low` range.
*   **Use Large Whitespace:** Use `spacing.20` and `spacing.24` to separate major content blocks. 
*   **Focus on Texture:** Suggest the "feeling" of metal through the copper accents and the matte charcoal backgrounds.

### Don't:
*   **No People:** Never use stock photos of workers or customers. Focus on the raw materials, the machinery, or the precision of the service.
*   **No "Web 2.0" Borders:** Avoid 1px borders or high-contrast dividers that break the seamless, "machined" feel of the UI.
*   **No Default Colors:** Never use a pure `#000000` black or pure `#FFFFFF` white. Always use the specified tokens to maintain the "warm" industrial tone.
*   **No Rounded Corners on Large Containers:** Large sections and cards should use `sm` (0.125rem) or `none` (0px) roundedness to maintain a sense of structural rigidity.