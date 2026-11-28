#!/usr/bin/env python3
"""Combine before/after images into labelled side-by-side pairs plus a contact sheet.

Usage: python3 make_pairs.py <config.json> <out_dir>

config.json:
{
  "label": "AI-generated illustration",          # corner tag on every pair; required
  "strip": "AI-GENERATED ILLUSTRATION · FOR EDUCATION · NOT A REAL RESULT",  # optional wording for the bottom strip
  "pairs": [
    {"name": "pair_1_jawline", "before": "raw/b1.png", "after": "raw/a1.png", "after_label": "12 WEEKS"},
    ...
  ]
}
Paths in the config are relative to the config file.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/Library/Fonts/Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"):
        try: return ImageFont.truetype(p, size)
        except OSError: pass
    return ImageFont.load_default()

def main(cfg_path, out_dir):
    cfg = json.load(open(cfg_path))
    label = cfg.get("label", "").strip()
    if not label:
        sys.exit("config needs a non-empty 'label' (e.g. 'AI-generated illustration')")
    base = os.path.dirname(os.path.abspath(cfg_path))
    os.makedirs(out_dir, exist_ok=True)
    W = int(cfg.get("width", 1200)); r = W / 900; g = round(16 * r)
    S = lambda v: round(v * r)
    thumbs = []
    for p in cfg["pairs"]:
        ims = [Image.open(os.path.join(base, p[k])).convert("RGB") for k in ("before", "after")]
        ims = [im.resize((W, int(im.height * W / im.width)), Image.LANCZOS) for im in ims]
        h = min(im.height for im in ims)
        out = Image.new("RGB", (W * 2 + g * 3, h + g * 2), (43, 27, 20))
        d = ImageDraw.Draw(out)
        for k, im in enumerate(ims):
            x = g + k * (W + g)
            out.paste(im.crop((0, 0, W, h)), (x, g))
            t = "BEFORE" if k == 0 else f"AFTER · {p['after_label']}"
            fn = font(S(30)); bw = d.textlength(t, font=fn) + S(40)
            d.rounded_rectangle((x + S(24), g + h - S(80), x + S(24) + bw, g + h - S(30)), S(25),
                                fill=(30, 20, 15) if k == 0 else (240, 200, 80))
            d.text((x + S(44), g + h - S(72)), t, font=fn,
                   fill=(255, 255, 255) if k == 0 else (30, 20, 15))
        fn = font(S(22))
        d.text((out.width - g - S(24) - d.textlength(label, font=fn), g + S(18)), label, font=fn,
               fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
        # Full-width strip under the photos so the label survives thumbnails.
        strip = cfg.get("strip", "AI-GENERATED ILLUSTRATION · FOR EDUCATION · NOT A REAL RESULT")
        framed = Image.new("RGB", (out.width, out.height + S(90)), (240, 200, 80))
        framed.paste(out, (0, 0))
        fd = ImageDraw.Draw(framed); sf = font(S(34))
        fd.text(((out.width - fd.textlength(strip, font=sf)) / 2, out.height + S(26)), strip, font=sf, fill=(30, 20, 15))
        out = framed
        out.save(os.path.join(out_dir, p["name"] + ".jpg"), quality=92, subsampling=0)
        thumbs.append(out.resize((out.width // 4, out.height // 4)))
    cw, ch = max(t.width for t in thumbs), max(t.height for t in thumbs)
    rows = (len(thumbs) + 1) // 2
    sheet = Image.new("RGB", (cw * 2, ch * rows), (255, 255, 255))
    for n, t in enumerate(thumbs):
        sheet.paste(t, ((n % 2) * cw, (n // 2) * ch))
    sheet.save(os.path.join(out_dir, "contact_sheet.jpg"), quality=85)
    print(f"wrote {len(thumbs)} pairs and contact_sheet.jpg to {out_dir}")

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
