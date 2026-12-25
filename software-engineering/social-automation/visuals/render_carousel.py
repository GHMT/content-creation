#!/usr/bin/env python3
"""
LinkedIn PDF Carousel Generator — Stripe Editorial Light (1080x1350 / 4:5 Portrait)
-----------------------------------------------------------------------------------
Reads a JSON carousel spec and outputs:
  1. <slug>.html       — Multi-slide print-ready HTML in Stripe Editorial Light
  2. <slug>.pdf        — Ready-to-upload LinkedIn Document Carousel PDF
  3. <slug>-cover.png  — Slide 1 preview image

Usage:
  python3 render_carousel.py agentops-diligence-carousel.json
"""

import html
import json
import os
import subprocess
import sys
from pathlib import Path

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def esc(s: str) -> str:
    return html.escape(str(s))


def map_accent(hex_color: str) -> tuple[str, str]:
    """Map accent to restrained Stripe Editorial Light (main, soft_bg)."""
    h = (hex_color or "").lower()
    if h in ("#10b981", "#059669"):
        return ("#059669", "#ecfdf5")
    if h in ("#f59e0b", "#d97706"):
        return ("#d97706", "#fffbeb")
    if h in ("#f43f5e", "#e11d48"):
        return ("#e11d48", "#fff1f2")
    return ("#2563eb", "#eff6ff")


def render_slide_html(slide: dict, idx: int, total: int, meta: dict) -> str:
    stype = slide.get("type", "content")
    accent, soft = map_accent(slide.get("accent", "#2563eb"))
    page_label = f"{idx + 1:02d} / {total:02d}"

    # Progress dots across slides
    dots = "".join(
        f'<span class="pdot {"active" if i == idx else ""}"></span>'
        for i in range(total)
    )
    footer = f"""
      <div class="slide-footer">
        <div class="progress-dots">{dots}</div>
        <span class="page-num">{page_label}</span>
      </div>
    """

    if stype == "cover":
        return f"""
        <section class="slide cover" style="--accent: {accent}; --soft: {soft};">
          <div class="eyebrow"><span class="dot"></span>{esc(slide['eyebrow'])}</div>
          <h1 class="cover-title">{esc(slide['title'])}</h1>
          <p class="cover-sub">{esc(slide['subtitle'])}</p>
          <div class="cover-card">
            <span class="cover-pill">{esc(slide.get('swipe_cue', 'Swipe to read  →'))}</span>
            <span class="cover-meta">{total} SLIDES · 2 MIN READ</span>
          </div>
          {footer}
        </section>
        """

    if stype == "summary":
        items_html = "".join(
            f"""<div class="sum-row">
                  <span class="sum-num">{i + 1:02d}</span>
                  <div>
                    <div class="sum-head">{esc(it['head'])}</div>
                    <div class="sum-sub">{esc(it['sub'])}</div>
                  </div>
                </div>"""
            for i, it in enumerate(slide["items"])
        )
        return f"""
        <section class="slide summary" style="--accent: {accent}; --soft: {soft};">
          <div class="eyebrow"><span class="dot"></span>{esc(slide['eyebrow'])}</div>
          <h2 class="slide-title">{esc(slide['title'])}</h2>
          <div class="sum-list">{items_html}</div>
          {footer}
        </section>
        """

    if stype == "closing":
        return f"""
        <section class="slide closing" style="--accent: {accent}; --soft: {soft};">
          <div class="eyebrow"><span class="dot"></span>{esc(slide['eyebrow'])}</div>
          <h2 class="closing-quote">“{esc(slide['quote'])}”</h2>
          <p class="closing-sub">{esc(slide['sub'])}</p>
          <div class="closing-pill">{esc(slide.get('tagline', 'Save & share with your engineering team'))}</div>
          {footer}
        </section>
        """

    bullets_html = "".join(
        f"""<div class="bullet-row">
              <span class="bullet-num">{i + 1:02d}</span>
              <span>{esc(b)}</span>
            </div>"""
        for i, b in enumerate(slide.get("bullets", []))
    )
    callout_html = ""
    if slide.get("callout"):
        callout_html = f"""
        <div class="callout">
          <div class="callout-label">{esc(slide.get('callout_label', 'KEY SIGNAL'))}</div>
          <div class="callout-text">{esc(slide['callout'])}</div>
        </div>
        """

    return f"""
    <section class="slide content" style="--accent: {accent}; --soft: {soft};">
      <div class="eyebrow"><span class="dot"></span>{esc(slide.get('badge', f'POINT {idx:02d}'))}</div>
      <h2 class="slide-title">{esc(slide['title'])}</h2>
      <p class="slide-lead">{esc(slide.get('lead', ''))}</p>
      <div class="bullets">{bullets_html}</div>
      {callout_html}
      {footer}
    </section>
    """


def build_carousel_html(spec: dict) -> str:
    slides = spec["slides"]
    total = len(slides)
    slides_html = "\n".join(
        render_slide_html(s, i, total, spec) for i, s in enumerate(slides)
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>{esc(spec['title'])}</title>
<style>
  @page {{
    size: 1080px 1350px;
    margin: 0;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #e2e8f0;
    color: #0f172a;
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  .slide {{
    width: 1080px;
    height: 1350px;
    padding: 92px 86px 112px 86px;
    position: relative;
    display: flex;
    flex-direction: column;
    justify-content: center;
    background: linear-gradient(180deg, #ffffff 0%, #f4f6fa 100%);
    page-break-after: always;
    overflow: hidden;
  }}
  .slide::before {{
    content: "";
    position: absolute;
    inset: 0;
    background-image: radial-gradient(rgba(15, 23, 42, 0.075) 1.2px, transparent 1.2px);
    background-size: 36px 36px;
    pointer-events: none;
  }}
  .slide::after {{
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 8px;
    background: linear-gradient(90deg, #2563eb 0%, #059669 100%);
  }}
  .slide > * {{ position: relative; z-index: 2; }}

  .eyebrow {{
    display: inline-flex;
    align-items: center;
    gap: 10px;
    align-self: flex-start;
    padding: 9px 18px;
    border-radius: 8px;
    font-family: "SF Mono", ui-monospace, "JetBrains Mono", Menlo, monospace;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 1.2px;
    color: var(--accent);
    background: var(--soft);
    border: 1px solid rgba(37, 99, 235, 0.22);
    margin-bottom: 34px;
  }}
  .eyebrow .dot {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--accent);
  }}

  /* Cover */
  .cover-title {{
    font-size: 76px;
    line-height: 1.07;
    font-weight: 900;
    letter-spacing: -1.8px;
    color: #0f172a;
    margin-bottom: 34px;
  }}
  .cover-sub {{
    font-size: 30px;
    line-height: 1.48;
    color: #475569;
    max-width: 860px;
    margin-bottom: 58px;
  }}
  .cover-card {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 26px 32px;
    border-radius: 16px;
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    box-shadow: 0 12px 32px rgba(15, 23, 42, 0.06);
  }}
  .cover-pill {{
    font-size: 24px;
    font-weight: 800;
    color: var(--accent);
  }}
  .cover-meta {{
    font-family: "SF Mono", ui-monospace, Menlo, monospace;
    font-size: 15px;
    font-weight: 700;
    color: #64748b;
    letter-spacing: 1px;
  }}

  /* Content */
  .slide-title {{
    font-size: 52px;
    line-height: 1.14;
    font-weight: 800;
    letter-spacing: -1px;
    color: #0f172a;
    margin-bottom: 22px;
  }}
  .slide-lead {{
    font-size: 26px;
    line-height: 1.45;
    color: #475569;
    margin-bottom: 40px;
  }}
  .bullets {{
    display: flex;
    flex-direction: column;
    gap: 20px;
    margin-bottom: 40px;
  }}
  .bullet-row {{
    display: flex;
    gap: 20px;
    align-items: flex-start;
    font-size: 25px;
    line-height: 1.42;
    color: #1e293b;
    background: #ffffff;
    border: 1.2px solid #e2e8f0;
    box-shadow: 0 6px 20px rgba(15, 23, 42, 0.045);
    padding: 24px 28px;
    border-radius: 14px;
  }}
  .bullet-num {{
    font-family: "SF Mono", ui-monospace, Menlo, monospace;
    font-size: 18px;
    font-weight: 800;
    color: var(--accent);
    background: var(--soft);
    padding: 6px 10px;
    border-radius: 8px;
    line-height: 1;
    margin-top: 2px;
  }}
  .callout {{
    padding: 26px 30px;
    border-radius: 14px;
    background: var(--soft);
    border-left: 5px solid var(--accent);
  }}
  .callout-label {{
    font-family: "SF Mono", ui-monospace, Menlo, monospace;
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 1.4px;
    color: var(--accent);
    margin-bottom: 8px;
  }}
  .callout-text {{
    font-size: 23px;
    line-height: 1.45;
    color: #0f172a;
    font-weight: 600;
  }}

  /* Summary */
  .sum-list {{
    display: flex;
    flex-direction: column;
    gap: 18px;
    margin-top: 10px;
  }}
  .sum-row {{
    display: flex;
    gap: 24px;
    align-items: center;
    padding: 22px 26px;
    border-radius: 14px;
    background: #ffffff;
    border: 1.2px solid #e2e8f0;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.045);
  }}
  .sum-num {{
    font-family: "SF Mono", ui-monospace, Menlo, monospace;
    font-size: 26px;
    font-weight: 800;
    color: var(--accent);
    background: var(--soft);
    padding: 10px 14px;
    border-radius: 10px;
    min-width: 60px;
    text-align: center;
  }}
  .sum-head {{
    font-size: 24px;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 4px;
  }}
  .sum-sub {{
    font-size: 19px;
    color: #475569;
  }}

  /* Closing */
  .closing-quote {{
    font-size: 56px;
    line-height: 1.18;
    font-weight: 900;
    letter-spacing: -1px;
    color: #0f172a;
    margin-bottom: 34px;
  }}
  .closing-sub {{
    font-size: 27px;
    line-height: 1.48;
    color: #475569;
    margin-bottom: 50px;
  }}
  .closing-pill {{
    display: inline-block;
    align-self: flex-start;
    padding: 20px 30px;
    border-radius: 14px;
    background: #ffffff;
    border: 1.5px solid #cbd5e1;
    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
    font-size: 21px;
    font-weight: 700;
    color: #0f172a;
  }}

  /* Footer (no brand signature) */
  .slide-footer {{
    position: absolute;
    left: 86px;
    right: 86px;
    bottom: 48px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 22px;
    border-top: 1px solid #e2e8f0;
  }}
  .progress-dots {{
    display: flex;
    gap: 8px;
    align-items: center;
  }}
  .pdot {{
    width: 10px;
    height: 10px;
    border-radius: 5px;
    background: #cbd5e1;
  }}
  .pdot.active {{
    width: 30px;
    background: var(--accent);
  }}
  .page-num {{
    font-family: "SF Mono", ui-monospace, Menlo, monospace;
    font-size: 16px;
    font-weight: 700;
    color: #64748b;
  }}
</style>
</head>
<body>
{slides_html}
</body>
</html>
"""


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 render_carousel.py <carousel_spec.json>")
        sys.exit(1)

    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out_dir = spec_path.parent
    html_path = out_dir / f"{spec['slug']}.html"
    pdf_path = out_dir / f"{spec['slug']}.pdf"
    cover_png = out_dir / f"{spec['slug']}-cover.png"

    html_path.write_text(build_carousel_html(spec), encoding="utf-8")
    print(f"Wrote carousel HTML: {html_path}")

    if os.path.exists(CHROME_BIN):
        pdf_cmd = [
            CHROME_BIN,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--user-data-dir=/tmp/chrome-headless-visuals",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            f"file://{html_path}",
        ]
        res = subprocess.run(pdf_cmd, capture_output=True, text=True)
        if res.returncode == 0 and pdf_path.exists():
            print(f"Wrote LinkedIn PDF:  {pdf_path}")

        png_cmd = [
            CHROME_BIN,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            "--user-data-dir=/tmp/chrome-headless-visuals",
            "--window-size=1080,1350",
            f"--screenshot={cover_png}",
            f"file://{html_path}",
        ]
        res2 = subprocess.run(png_cmd, capture_output=True, text=True)
        if res2.returncode == 0 and cover_png.exists():
            print(f"Wrote cover PNG:     {cover_png}")


if __name__ == "__main__":
    main()
