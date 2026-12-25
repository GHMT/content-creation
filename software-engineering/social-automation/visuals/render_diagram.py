#!/usr/bin/env python3
"""
Multi-Layout Animated Architecture Diagram Generator (LinkedIn & X)
-------------------------------------------------------------------
Stripe Editorial Light Design System (default) — restrained 2-accent palette,
crisp Sans + Monospace typography, minimal vector icons, soft diffused elevation,
no competing bottom scrub bar, zero brand signature.

Supports 8 animated 1080x1080 layouts:
  1. pipeline_loop     2. hub_and_spoke     3. split_comparison
  4. concentric_rings  5. layered_stack     6. cheatsheet_grid
  7. decision_tree     8. maturity_ladder

Usage:
  python3 render_diagram.py <spec.json> [more.json ...]
"""

import base64
import json
import os
import re
import subprocess
import sys
from pathlib import Path

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def build_html(spec: dict) -> str:
    spec_json = json.dumps(spec)
    title = spec["title"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #e2e8f0;
    color: #0f172a;
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 100vh;
    overflow: hidden;
  }}
  .stage-wrap {{
    position: relative;
    width: 1080px;
    height: 1080px;
    box-shadow: 0 24px 70px rgba(15, 23, 42, 0.14);
  }}
  canvas {{ display: block; width: 1080px; height: 1080px; }}
  .toolbar {{
    position: fixed; bottom: 20px; right: 20px; display: flex; gap: 10px; z-index: 99;
    background: rgba(255, 255, 255, 0.94); border: 1px solid #cbd5e1;
    padding: 10px 14px; border-radius: 12px; backdrop-filter: blur(8px);
    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
  }}
  .toolbar button {{
    background: #2563eb; color: #fff; border: none; padding: 8px 14px; border-radius: 8px;
    font-size: 13px; font-weight: 600; cursor: pointer;
  }}
  .toolbar button:hover {{ background: #1d4ed8; }}
  .toolbar button.secondary {{ background: #f1f5f9; color: #0f172a; border: 1px solid #cbd5e1; }}
  .toolbar button.secondary:hover {{ background: #e2e8f0; }}
  .toolbar button:disabled {{ opacity: 0.6; cursor: wait; }}
  body.headless .toolbar {{ display: none; }}
</style>
</head>
<body>
  <div class="stage-wrap">
    <canvas id="canvas" width="1080" height="1080"></canvas>
  </div>
  <div class="toolbar" id="toolbar">
    <button id="gifBtn">Download 8s Seamless GIF (.gif)</button>
    <button id="recordBtn" class="secondary">Record .webm</button>
    <button id="pngBtn" class="secondary">Download PNG</button>
  </div>
  <div id="gif-export-output" style="display:none"></div>

<script>
if (navigator.webdriver || location.search.includes('headless=1')) {{
  document.body.classList.add('headless');
}}

const SPEC = {spec_json};
const LAYOUT = SPEC.layout || 'pipeline_loop';
const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
const W = 1080, H = 1080;

const SANS = '-apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif';
const MONO = '"SF Mono", ui-monospace, "JetBrains Mono", Menlo, monospace';

// Stripe Editorial Light Palette (restrained, high-contrast, executive)
const T = {{
  bgTop: '#ffffff',
  bgBot: '#f4f6fa',
  dot: 'rgba(15, 23, 42, 0.075)',
  card: '#ffffff',
  cardSoft: '#f8fafc',
  border: '#e2e8f0',
  borderStrong: '#cbd5e1',
  ink: '#0f172a',
  body: '#334155',
  muted: '#64748b',
  primary: '#2563eb',     // Stripe Cobalt
  primarySoft: '#eff6ff',
  emerald: '#059669',     // Verified / Outcome
  emeraldSoft: '#ecfdf5',
  amber: '#d97706',       // Retry / Holdout / Alert
  amberSoft: '#fffbeb',
  rose: '#e11d48',        // Legacy / Pitfall
  roseSoft: '#fff1f2',
  lineIdle: '#cbd5e1',
  shadow: 'rgba(15, 23, 42, 0.06)',
}};

// Map legacy bright dark-mode accents cleanly onto restrained Stripe Editorial tones
function mapAccent(hex) {{
  if (!hex) return T.primary;
  const h = hex.toLowerCase();
  if (h === '#10b981' || h === '#059669') return T.emerald;
  if (h === '#f59e0b' || h === '#d97706') return T.amber;
  if (h === '#f43f5e' || h === '#e11d48') return T.rose;
  if (h === '#64748b') return '#475569';
  return T.primary; // Unify cyan/indigo/purple into crisp Stripe Cobalt
}}

function softFill(accent) {{
  if (accent === T.emerald) return T.emeraldSoft;
  if (accent === T.amber) return T.amberSoft;
  if (accent === T.rose) return T.roseSoft;
  return T.primarySoft;
}}

function roundRect(ctx, x, y, w, h, r) {{
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}}

function bezierPoint(p0, p1, p2, p3, t) {{
  const u = 1 - t;
  const tt = t * t, uu = u * u;
  return {{
    x: uu * u * p0.x + 3 * uu * t * p1.x + 3 * u * tt * p2.x + tt * t * p3.x,
    y: uu * u * p0.y + 3 * uu * t * p1.y + 3 * u * tt * p2.y + tt * t * p3.y,
  }};
}}

// Crisp 18px minimal vector stroke icons
function drawIcon(name, cx, cy, color) {{
  ctx.save();
  ctx.strokeStyle = color;
  ctx.fillStyle = color;
  ctx.lineWidth = 1.75;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  ctx.beginPath();
  if (name === 'doc') {{
    roundRect(ctx, cx - 7, cy - 8, 14, 16, 2.5); ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx - 3.5, cy - 3); ctx.lineTo(cx + 3.5, cy - 3);
    ctx.moveTo(cx - 3.5, cy + 1); ctx.lineTo(cx + 3.5, cy + 1);
    ctx.moveTo(cx - 3.5, cy + 5); ctx.lineTo(cx + 1, cy + 5);
    ctx.stroke();
  }} else if (name === 'graph') {{
    ctx.arc(cx - 5, cy - 4, 2.5, 0, Math.PI * 2); ctx.stroke();
    ctx.beginPath(); ctx.arc(cx + 5, cy - 4, 2.5, 0, Math.PI * 2); ctx.stroke();
    ctx.beginPath(); ctx.arc(cx, cy + 5, 2.5, 0, Math.PI * 2); ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx - 3, cy - 2); ctx.lineTo(cx - 1, cy + 3);
    ctx.moveTo(cx + 3, cy - 2); ctx.lineTo(cx + 1, cy + 3);
    ctx.stroke();
  }} else if (name === 'box') {{
    roundRect(ctx, cx - 8, cy - 7, 16, 14, 3); ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx - 4, cy - 1); ctx.lineTo(cx - 1, cy + 2); ctx.lineTo(cx - 4, cy + 5);
    ctx.moveTo(cx + 1, cy + 5); ctx.lineTo(cx + 5, cy + 5);
    ctx.stroke();
  }} else if (name === 'shield') {{
    ctx.moveTo(cx, cy - 8);
    ctx.lineTo(cx + 7, cy - 5);
    ctx.lineTo(cx + 7, cy + 1);
    ctx.quadraticCurveTo(cx + 7, cy + 6.5, cx, cy + 9);
    ctx.quadraticCurveTo(cx - 7, cy + 6.5, cx - 7, cy + 1);
    ctx.lineTo(cx - 7, cy - 5);
    ctx.closePath();
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx - 2.8, cy + 0.5); ctx.lineTo(cx - 0.5, cy + 3); ctx.lineTo(cx + 3.5, cy - 2);
    ctx.stroke();
  }} else if (name === 'rocket') {{
    ctx.arc(cx, cy, 7.5, 0, Math.PI * 2); ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx - 3, cy); ctx.lineTo(cx - 0.5, cy + 2.8); ctx.lineTo(cx + 4, cy - 2.8);
    ctx.stroke();
  }} else {{
    ctx.arc(cx, cy, 5, 0, Math.PI * 2); ctx.stroke();
  }}
  ctx.restore();
}}

function drawBackground() {{
  const grad = ctx.createLinearGradient(0, 0, 0, H);
  grad.addColorStop(0, T.bgTop);
  grad.addColorStop(1, T.bgBot);
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, W, H);

  // Subtle architectural dot grid
  ctx.fillStyle = T.dot;
  for (let gx = 36; gx < W; gx += 36) {{
    for (let gy = 36; gy < H; gy += 36) {{
      ctx.beginPath();
      ctx.arc(gx, gy, 1.1, 0, Math.PI * 2);
      ctx.fill();
    }}
  }}

  // Crisp top architectural accent rule (Stripe-style)
  const topGrad = ctx.createLinearGradient(70, 0, 1010, 0);
  topGrad.addColorStop(0, T.primary);
  topGrad.addColorStop(1, T.emerald);
  ctx.fillStyle = topGrad;
  ctx.fillRect(0, 0, W, 6);
}}

function drawHeader() {{
  const eyebrow = SPEC.eyebrow;
  ctx.font = '700 12px ' + MONO;
  const pillW = Math.max(170, ctx.measureText(eyebrow).width + 38);
  roundRect(ctx, 70, 50, pillW, 30, 6);
  ctx.fillStyle = T.primarySoft;
  ctx.fill();
  ctx.strokeStyle = 'rgba(37, 99, 235, 0.25)';
  ctx.lineWidth = 1;
  ctx.stroke();

  ctx.fillStyle = T.primary;
  ctx.beginPath(); ctx.arc(86, 65, 3.5, 0, Math.PI * 2); ctx.fill();
  ctx.fillText(eyebrow, 98, 69);

  ctx.fillStyle = T.ink;
  ctx.font = '800 37px ' + SANS;
  ctx.fillText(SPEC.title, 70, 128);

  ctx.fillStyle = T.muted;
  ctx.font = '400 18.5px ' + SANS;
  ctx.fillText(SPEC.subtitle, 70, 162);

  // Crisp hairline header divider
  ctx.strokeStyle = T.border;
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(70, 186);
  ctx.lineTo(1010, 186);
  ctx.stroke();
}}

function drawFooter() {{
  // Clean editorial hairline footer (no competing video progress bar, no brand handle)
  ctx.strokeStyle = T.border;
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(70, 976);
  ctx.lineTo(1010, 976);
  ctx.stroke();

  ctx.fillStyle = T.muted;
  ctx.font = '500 13px ' + MONO;
  ctx.fillText(SPEC.footer_left || '', 70, 1012);

  if (SPEC.footer_right) {{
    ctx.font = '700 12px ' + MONO;
    const rw = ctx.measureText(SPEC.footer_right).width + 24;
    roundRect(ctx, 1010 - rw, 994, rw, 26, 6);
    ctx.fillStyle = T.emeraldSoft;
    ctx.fill();
    ctx.strokeStyle = 'rgba(5, 150, 105, 0.25)';
    ctx.lineWidth = 1;
    ctx.stroke();
    ctx.fillStyle = T.emerald;
    ctx.textAlign = 'center';
    ctx.fillText(SPEC.footer_right, 1010 - rw / 2, 1011);
    ctx.textAlign = 'left';
  }}
}}

function drawCardBase(x, y, w, h, r, active, accent) {{
  ctx.save();
  roundRect(ctx, x, y, w, h, r);
  ctx.fillStyle = T.card;
  ctx.shadowColor = active ? accent + '26' : T.shadow;
  ctx.shadowBlur = active ? 24 : 18;
  ctx.shadowOffsetY = active ? 8 : 5;
  ctx.fill();
  ctx.shadowBlur = 0;
  ctx.shadowOffsetY = 0;
  ctx.lineWidth = active ? 2 : 1.2;
  ctx.strokeStyle = active ? accent : T.border;
  ctx.stroke();
  ctx.restore();
}}

function drawArrowHead(x, y, angle, color) {{
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(angle);
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.lineTo(-10, -5.5);
  ctx.lineTo(-10, 5.5);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}}

function drawPacket(x, y, color, radius = 6.5) {{
  ctx.save();
  // Soft halo ring
  ctx.beginPath();
  ctx.arc(x, y, radius + 5, 0, Math.PI * 2);
  ctx.fillStyle = color + '24';
  ctx.fill();
  // Crisp solid center dot
  ctx.beginPath();
  ctx.arc(x, y, radius, 0, Math.PI * 2);
  ctx.fillStyle = '#ffffff';
  ctx.fill();
  ctx.lineWidth = 3;
  ctx.strokeStyle = color;
  ctx.stroke();
  ctx.restore();
}}

// =========================================================================
// LAYOUT 1: pipeline_loop
// =========================================================================
function renderPipelineLoop(cycleT) {{
  const nodeIds = SPEC.nodes.map(n => n.id);
  const EL = SPEC.edge_labels || {{
    e1: 'Parse Spec', e2: 'Dispatch DAG', e3: 'Open PR Artifact',
    e_retry: 'Fail → Auto-Fix', e4: 'Pass → Verified',
  }};
  const EDGES = [
    {{ id: 'e1', color: T.primary, label: EL.e1, p0: {{x:350,y:330}}, p1: {{x:375,y:330}}, p2: {{x:375,y:330}}, p3: {{x:400,y:330}}, startT: 0.04, endT: 0.16 }},
    {{ id: 'e2', color: T.primary, label: EL.e2, p0: {{x:680,y:330}}, p1: {{x:705,y:330}}, p2: {{x:705,y:330}}, p3: {{x:730,y:330}}, startT: 0.20, endT: 0.32 }},
    {{ id: 'e3', color: T.primary, label: EL.e3, p0: {{x:895,y:420}}, p1: {{x:895,y:492}}, p2: {{x:855,y:490}}, p3: {{x:855,y:550}}, startT: 0.36, endT: 0.48 }},
    {{ id: 'e_retry', color: T.amber, label: EL.e_retry, dashed: true, p0: {{x:730,y:550}}, p1: {{x:730,y:475}}, p2: {{x:805,y:485}}, p3: {{x:805,y:420}}, startT: 0.52, endT: 0.65 }},
    {{ id: 'e4', color: T.emerald, label: EL.e4, p0: {{x:630,y:648}}, p1: {{x:545,y:648}}, p2: {{x:495,y:648}}, p3: {{x:410,y:648}}, startT: 0.72, endT: 0.88 }},
  ];

  for (const e of EDGES) {{
    const active = cycleT >= e.startT && cycleT <= e.endT;
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(e.p0.x, e.p0.y);
    ctx.bezierCurveTo(e.p1.x, e.p1.y, e.p2.x, e.p2.y, e.p3.x, e.p3.y);
    ctx.strokeStyle = active ? e.color : T.lineIdle;
    ctx.lineWidth = active ? 2.8 : 1.8;
    if (e.dashed) {{ ctx.setLineDash([6, 6]); ctx.lineDashOffset = -cycleT * 220; }}
    ctx.stroke();
    ctx.restore();

    const prev = bezierPoint(e.p0, e.p1, e.p2, e.p3, 0.95);
    drawArrowHead(e.p3.x, e.p3.y, Math.atan2(e.p3.y - prev.y, e.p3.x - prev.x), active ? e.color : '#94a3b8');

    if (e.id === 'e_retry' || e.id === 'e4' || e.id === 'e3') {{
      const mid = bezierPoint(e.p0, e.p1, e.p2, e.p3, 0.5);
      let lx = mid.x, ly = mid.y;
      if (e.id === 'e_retry') {{ lx -= 98; ly -= 4; }}
      if (e.id === 'e3') {{ lx += 88; ly -= 4; }}
      if (e.id === 'e4') {{ ly += 32; }}
      ctx.save();
      ctx.font = '700 11.5px ' + MONO;
      const tw = ctx.measureText(e.label).width;
      roundRect(ctx, lx - tw / 2 - 12, ly - 13, tw + 24, 26, 6);
      ctx.fillStyle = active ? softFill(e.color) : '#ffffff';
      ctx.fill();
      ctx.strokeStyle = active ? e.color : T.borderStrong;
      ctx.lineWidth = 1.2;
      ctx.stroke();
      ctx.fillStyle = active ? e.color : T.body;
      ctx.textAlign = 'center';
      ctx.fillText(e.label, lx, ly + 4);
      ctx.restore();
    }}

    if (active) {{
      const localT = (cycleT - e.startT) / (e.endT - e.startT);
      const pt = bezierPoint(e.p0, e.p1, e.p2, e.p3, localT);
      drawPacket(pt.x, pt.y, e.color, 6.5);
    }}
  }}

  const windows = {{
    [nodeIds[0]]: [[0.00, 0.09]], [nodeIds[1]]: [[0.14, 0.24]],
    [nodeIds[2]]: [[0.30, 0.40], [0.62, 0.72]], [nodeIds[3]]: [[0.46, 0.56], [0.68, 0.76]],
    [nodeIds[4]]: [[0.85, 0.98]],
  }};
  const defaultIcons = ['doc', 'graph', 'box', 'shield', 'rocket'];

  SPEC.nodes.forEach((n, nIdx) => {{
    const accent = mapAccent(n.accent);
    const y = nIdx >= 3 ? 550 : 238;
    const h = nIdx >= 3 ? 196 : 182;
    let pulse = 0;
    for (const [s, e] of (windows[n.id] || [])) {{
      if (cycleT >= s && cycleT <= e) {{
        const mid = (s + e) / 2, half = (e - s) / 2;
        pulse = Math.max(pulse, 1 - Math.abs(cycleT - mid) / half);
      }}
    }}
    const active = pulse > 0.1;
    drawCardBase(n.x, y, n.w, h, 14, active, accent);

    // Subtle left-top icon box
    roundRect(ctx, n.x + 20, y + 18, 32, 32, 8);
    ctx.fillStyle = softFill(accent); ctx.fill();
    drawIcon(n.icon || defaultIcons[nIdx], n.x + 36, y + 34, accent);

    // Mono step + badge
    ctx.fillStyle = accent;
    ctx.font = '700 11px ' + MONO;
    ctx.fillText(n.step + ' · ' + n.badge, n.x + 62, y + 38);

    // Node title
    ctx.fillStyle = T.ink;
    ctx.font = '800 21px ' + SANS;
    ctx.fillText(n.title, n.x + 20, y + 78);

    // Hairline divider
    ctx.strokeStyle = '#f1f5f9'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(n.x + 20, y + 92); ctx.lineTo(n.x + n.w - 20, y + 92); ctx.stroke();

    // Details
    ctx.font = '500 14.5px ' + SANS;
    n.details.forEach((line, idx) => {{
      const ly = y + 118 + idx * 25;
      ctx.fillStyle = accent; ctx.fillText('›', n.x + 20, ly);
      ctx.fillStyle = T.body; ctx.fillText(line, n.x + 34, ly);
    }});
  }});

  // Bottom Governance Panel
  drawCardBase(70, 804, 940, 134, 14, false, T.primary);
  roundRect(ctx, 70, 804, 940, 4, 2);
  ctx.fillStyle = T.primary; ctx.fill();

  ctx.fillStyle = T.primary;
  ctx.font = '700 12px ' + MONO;
  ctx.fillText(SPEC.governance_title || 'FACTORY GOVERNANCE & SAFETY LAYER', 96, 838);

  const items = SPEC.governance_items || [
    ['Light vs. Dark Factory', 'Human gates on auth, IAM & billing'],
    ['Zero Comprehension Debt', 'Visual execution records over diffs'],
    ['Cheat-Proof Holdout QA', 'Grading suites hidden from agents'],
  ];
  items.forEach(([head, sub], i) => {{
    const bx = 96 + i * 305;
    ctx.fillStyle = T.ink; ctx.font = '700 16px ' + SANS; ctx.fillText(head, bx, 874);
    ctx.fillStyle = T.muted; ctx.font = '400 13.5px ' + SANS; ctx.fillText(sub, bx, 900);
  }});
}}

// =========================================================================
// LAYOUT 2: hub_and_spoke
// =========================================================================
function renderHubAndSpoke(cycleT) {{
  const cx = 540, cy = 560;
  const hub = SPEC.hub;
  const spokes = SPEC.spokes;
  const N = spokes.length;
  const radiusX = 345, radiusY = 260;

  ctx.save();
  ctx.beginPath();
  ctx.ellipse(cx, cy, 225, 175, 0, 0, Math.PI * 2);
  ctx.strokeStyle = 'rgba(37, 99, 235, 0.24)';
  ctx.lineWidth = 1.5;
  ctx.setLineDash([6, 7]);
  ctx.lineDashOffset = -cycleT * 180;
  ctx.stroke();
  ctx.restore();

  if (SPEC.ring_label) {{
    ctx.save();
    ctx.font = '700 11px ' + MONO;
    const tw = ctx.measureText(SPEC.ring_label).width;
    roundRect(ctx, cx - tw / 2 - 14, cy - 175 - 12, tw + 28, 24, 6);
    ctx.fillStyle = '#ffffff'; ctx.fill();
    ctx.strokeStyle = 'rgba(37, 99, 235, 0.3)'; ctx.lineWidth = 1; ctx.stroke();
    ctx.fillStyle = T.primary; ctx.textAlign = 'center';
    ctx.fillText(SPEC.ring_label, cx, cy - 175 + 4);
    ctx.restore();
  }}

  const angles = [-Math.PI * 0.78, -Math.PI * 0.22, 0.0, Math.PI * 0.25, Math.PI * 0.75, Math.PI];
  const positions = spokes.map((s, i) => ({{
    x: cx + Math.cos(angles[i % angles.length]) * radiusX,
    y: cy + Math.sin(angles[i % angles.length]) * radiusY,
  }}));

  spokes.forEach((s, i) => {{
    const pos = positions[i];
    const accent = mapAccent(s.accent);
    const active = cycleT >= i / N && cycleT < (i + 1) / N;
    const localT = active ? (cycleT - i / N) * N : 0;

    ctx.save();
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(pos.x, pos.y);
    ctx.strokeStyle = active ? accent : T.lineIdle;
    ctx.lineWidth = active ? 2.8 : 1.6;
    ctx.stroke();
    ctx.restore();

    if (active) {{
      const pFrac = localT < 0.5 ? (localT / 0.5) : (1 - (localT - 0.5) / 0.5);
      drawPacket(cx + (pos.x - cx) * (0.28 + pFrac * 0.52), cy + (pos.y - cy) * (0.28 + pFrac * 0.52), accent, 6.5);
    }}
  }});

  spokes.forEach((s, i) => {{
    const pos = positions[i];
    const accent = mapAccent(s.accent);
    const cw = 232, ch = 108;
    const x = pos.x - cw / 2, y = pos.y - ch / 2;
    const active = cycleT >= i / N && cycleT < (i + 1) / N;
    drawCardBase(x, y, cw, ch, 14, active, accent);

    ctx.fillStyle = accent; ctx.font = '700 11px ' + MONO;
    ctx.fillText(s.badge, x + 18, y + 28);
    ctx.fillStyle = T.ink; ctx.font = '800 19px ' + SANS;
    ctx.fillText(s.title, x + 18, y + 58);
    ctx.fillStyle = T.muted; ctx.font = '500 13.5px ' + SANS;
    ctx.fillText(s.sub, x + 18, y + 84);
  }});

  const hw = 256, hh = 152, hx = cx - hw / 2, hy = cy - hh / 2;
  drawCardBase(hx, hy, hw, hh, 18, true, T.primary);
  ctx.textAlign = 'center';
  ctx.fillStyle = T.primary; ctx.font = '700 11.5px ' + MONO;
  ctx.fillText(hub.badge, cx, hy + 36);
  ctx.fillStyle = T.ink; ctx.font = '800 24px ' + SANS;
  ctx.fillText(hub.title, cx, hy + 74);
  ctx.fillStyle = T.body; ctx.font = '500 14px ' + SANS;
  ctx.fillText(hub.sub1, cx, hy + 105);
  ctx.fillStyle = T.muted;
  ctx.fillText(hub.sub2, cx, hy + 128);
  ctx.textAlign = 'left';
}}

// =========================================================================
// LAYOUT 3: split_comparison
// =========================================================================
function renderSplitComparison(cycleT) {{
  const sides = [
    {{ data: SPEC.left, x: 70, accent: T.rose }},
    {{ data: SPEC.right, x: 565, accent: T.emerald }},
  ];
  const colW = 445, colY = 216, colH = 724;

  sides.forEach((side, sIdx) => {{
    const d = side.data, x = side.x;
    drawCardBase(x, colY, colW, colH, 16, false, side.accent);

    // Top banner inside column
    roundRect(ctx, x + 20, colY + 20, colW - 40, 80, 12);
    ctx.fillStyle = softFill(side.accent); ctx.fill();
    ctx.strokeStyle = side.accent + '38'; ctx.lineWidth = 1; ctx.stroke();

    ctx.fillStyle = side.accent; ctx.font = '700 11.5px ' + MONO;
    ctx.fillText(d.badge, x + 38, colY + 46);
    ctx.fillStyle = T.ink; ctx.font = '800 23px ' + SANS;
    ctx.fillText(d.title, x + 38, colY + 80);

    const steps = d.steps;
    const stepH = 112, gap = 20, startY = colY + 122;
    const spineX = x + 44;

    ctx.save();
    ctx.strokeStyle = side.accent + '44'; ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(spineX, startY + 28);
    ctx.lineTo(spineX, startY + (steps.length - 1) * (stepH + gap) + 28);
    ctx.stroke();
    ctx.restore();

    const speedT = sIdx === 0 ? cycleT : ((cycleT * 2) % 1);
    const activeIdx = Math.min(steps.length - 1, Math.floor(speedT * steps.length));
    const totalSpan = (steps.length - 1) * (stepH + gap);
    drawPacket(spineX, startY + 28 + speedT * totalSpan, side.accent, 6);

    steps.forEach((st, idx) => {{
      const sy = startY + idx * (stepH + gap);
      const isAct = idx === activeIdx;

      ctx.save();
      roundRect(ctx, x + 68, sy, colW - 88, stepH, 12);
      ctx.fillStyle = isAct ? '#ffffff' : T.cardSoft;
      if (isAct) {{ ctx.shadowColor = side.accent + '22'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 4; }}
      ctx.fill();
      ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
      ctx.lineWidth = isAct ? 1.8 : 1;
      ctx.strokeStyle = isAct ? side.accent : T.border;
      ctx.stroke();
      ctx.restore();

      ctx.beginPath(); ctx.arc(spineX, sy + 28, isAct ? 7 : 5, 0, Math.PI * 2);
      ctx.fillStyle = isAct ? side.accent : '#ffffff'; ctx.fill();
      ctx.strokeStyle = side.accent; ctx.lineWidth = 2; ctx.stroke();

      ctx.fillStyle = side.accent; ctx.font = '700 11px ' + MONO;
      ctx.fillText(st.tag, x + 86, sy + 28);
      ctx.fillStyle = T.ink; ctx.font = '700 18px ' + SANS;
      ctx.fillText(st.title, x + 86, sy + 56);
      ctx.fillStyle = T.muted; ctx.font = '500 14px ' + SANS;
      ctx.fillText(st.detail, x + 86, sy + 84);
    }});

    roundRect(ctx, x + 20, colY + colH - 66, colW - 40, 46, 10);
    ctx.fillStyle = softFill(side.accent); ctx.fill();
    ctx.strokeStyle = side.accent + '44'; ctx.lineWidth = 1.2; ctx.stroke();
    ctx.textAlign = 'center';
    ctx.fillStyle = side.accent; ctx.font = '700 14px ' + SANS;
    ctx.fillText(d.outcome, x + colW / 2, colY + colH - 38);
    ctx.textAlign = 'left';
  }});

  // Crisp center VS pill
  ctx.save();
  ctx.beginPath(); ctx.arc(540, 560, 24, 0, Math.PI * 2);
  ctx.fillStyle = '#ffffff';
  ctx.shadowColor = T.shadow; ctx.shadowBlur = 12;
  ctx.fill();
  ctx.shadowBlur = 0;
  ctx.strokeStyle = T.borderStrong; ctx.lineWidth = 1.5; ctx.stroke();
  ctx.fillStyle = T.ink; ctx.font = '800 13px ' + MONO; ctx.textAlign = 'center';
  ctx.fillText('VS', 540, 565);
  ctx.restore();
}}

// =========================================================================
// LAYOUT 4: concentric_rings
// =========================================================================
function renderConcentricRings(cycleT) {{
  const cx = 540, cy = 580;
  const rings = SPEC.rings;
  const radii = [360, 272, 184, 102];
  const fills = ['#f8fafc', '#f1f5f9', '#eff6ff', '#ecfdf5'];
  const activeFills = ['#f1f5f9', '#e2e8f0', '#dbeafe', '#d1fae5'];

  rings.forEach((r, i) => {{
    const rad = radii[i];
    const accent = mapAccent(r.accent);
    const active = Math.floor(cycleT * rings.length) === i;
    ctx.save();
    ctx.beginPath(); ctx.arc(cx, cy, rad, 0, Math.PI * 2);
    ctx.fillStyle = active ? activeFills[i] : fills[i];
    ctx.fill();
    ctx.lineWidth = active ? 2.6 : 1.4;
    ctx.strokeStyle = active ? accent : T.borderStrong;
    ctx.stroke();
    ctx.restore();

    ctx.save();
    ctx.textAlign = 'center';
    if (i < 3) {{
      const ly = cy - rad + 32;
      ctx.fillStyle = accent; ctx.font = '700 11.5px ' + MONO; ctx.fillText(r.badge, cx, ly);
      ctx.fillStyle = T.ink; ctx.font = '800 18.5px ' + SANS; ctx.fillText(r.title, cx, ly + 23);
      ctx.fillStyle = T.muted; ctx.font = '500 13px ' + SANS; ctx.fillText(r.sub, cx, ly + 43);
    }} else {{
      ctx.fillStyle = accent; ctx.font = '700 11px ' + MONO; ctx.fillText(r.badge, cx, cy - 22);
      ctx.fillStyle = T.ink; ctx.font = '800 20px ' + SANS; ctx.fillText(r.title, cx, cy + 6);
      ctx.fillStyle = T.body; ctx.font = '500 13px ' + SANS; ctx.fillText(r.sub, cx, cy + 28);
    }}
    ctx.restore();
  }});

  const spokeAngles = [Math.PI * 0.22, Math.PI * 0.78, Math.PI * 1.18, Math.PI * 1.82];
  spokeAngles.forEach((a, idx) => {{
    const xOut = cx + Math.cos(a) * 350, yOut = cy + Math.sin(a) * 350;
    const xIn = cx + Math.cos(a) * 110, yIn = cy + Math.sin(a) * 110;
    ctx.save();
    ctx.strokeStyle = 'rgba(37, 99, 235, 0.45)'; ctx.lineWidth = 1.8;
    ctx.setLineDash([6, 6]); ctx.lineDashOffset = cycleT * 180;
    ctx.beginPath(); ctx.moveTo(xOut, yOut); ctx.lineTo(xIn, yIn); ctx.stroke();
    ctx.restore();
    drawArrowHead(xIn, yIn, Math.atan2(yIn - yOut, xIn - xOut), T.primary);
    const pT = (cycleT + idx * 0.25) % 1;
    drawPacket(xOut + (xIn - xOut) * pT, yOut + (yIn - yOut) * pT, T.primary, 6);
  }});
}}

// =========================================================================
// LAYOUT 5: layered_stack
// =========================================================================
function renderLayeredStack(cycleT) {{
  const layers = SPEC.layers, N = layers.length;
  const lx = 110, lw = 860, lh = 118, gap = 20, startY = 222;
  const leftRailX = 76, rightRailX = 1004;
  const topY = startY + 55, botY = startY + (N - 1) * (lh + gap) + 55;

  ctx.save();
  ctx.strokeStyle = 'rgba(37, 99, 235, 0.35)'; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(leftRailX, topY); ctx.lineTo(leftRailX, botY); ctx.stroke();
  drawArrowHead(leftRailX, botY, Math.PI / 2, T.primary);
  ctx.restore();

  ctx.save();
  ctx.strokeStyle = 'rgba(5, 150, 105, 0.38)'; ctx.lineWidth = 2.5;
  ctx.setLineDash([6, 6]); ctx.lineDashOffset = cycleT * 200;
  ctx.beginPath(); ctx.moveTo(rightRailX, botY); ctx.lineTo(rightRailX, topY); ctx.stroke();
  drawArrowHead(rightRailX, topY, -Math.PI / 2, T.emerald);
  ctx.restore();

  const downPhase = cycleT < 0.55;
  const frac = downPhase ? (cycleT / 0.55) : ((cycleT - 0.55) / 0.45);
  const activeIdx = downPhase ? Math.min(N - 1, Math.floor(frac * N)) : Math.max(0, N - 1 - Math.floor(frac * N));
  if (downPhase) drawPacket(leftRailX, topY + frac * (botY - topY), T.primary, 6.5);
  else drawPacket(rightRailX, botY - frac * (botY - topY), T.emerald, 6.5);

  layers.forEach((layer, i) => {{
    const y = startY + i * (lh + gap);
    const accent = mapAccent(layer.accent);
    const active = i === activeIdx;
    drawCardBase(lx, y, lw, lh, 14, active, accent);

    roundRect(ctx, lx, y + 18, 4.5, lh - 36, 2);
    ctx.fillStyle = accent; ctx.fill();

    ctx.fillStyle = accent; ctx.font = '700 11.5px ' + MONO;
    ctx.fillText(layer.step + ' · ' + layer.badge, lx + 26, y + 34);
    ctx.fillStyle = T.ink; ctx.font = '800 22px ' + SANS;
    ctx.fillText(layer.title, lx + 26, y + 66);
    ctx.fillStyle = T.muted; ctx.font = '500 14.5px ' + SANS;
    ctx.fillText(layer.sub, lx + 26, y + 94);

    let px = lx + lw - 22;
    ctx.font = '600 12px ' + MONO;
    [...layer.pills].reverse().forEach(p => {{
      const pw = ctx.measureText(p).width + 22;
      px -= pw;
      roundRect(ctx, px, y + 43, pw, 30, 6);
      ctx.fillStyle = active ? softFill(accent) : T.cardSoft; ctx.fill();
      ctx.strokeStyle = active ? accent + '66' : T.borderStrong; ctx.lineWidth = 1; ctx.stroke();
      ctx.fillStyle = active ? accent : T.body; ctx.textAlign = 'center';
      ctx.fillText(p, px + pw / 2, y + 62); ctx.textAlign = 'left';
      px -= 10;
    }});
  }});
}}

// =========================================================================
// LAYOUT 6: cheatsheet_grid
// =========================================================================
function renderCheatsheetGrid(cycleT) {{
  const cards = SPEC.cards;
  const cw = 455, ch = 222, gapX = 30, gapY = 22, startX = 70, startY = 220;
  const activeIdx = Math.min(cards.length - 1, Math.floor(cycleT * cards.length));

  cards.forEach((c, i) => {{
    const x = startX + (i % 2) * (cw + gapX);
    const y = startY + Math.floor(i / 2) * (ch + gapY);
    const accent = mapAccent(c.accent);
    const active = i === activeIdx;
    drawCardBase(x, y, cw, ch, 14, active, accent);

    roundRect(ctx, x + 20, y, cw - 40, 3.5, 2);
    ctx.fillStyle = accent; ctx.fill();

    ctx.fillStyle = accent; ctx.font = '700 11px ' + MONO;
    ctx.fillText(c.badge, x + 22, y + 32);
    ctx.fillStyle = T.ink; ctx.font = '800 22px ' + SANS;
    ctx.fillText(c.title, x + 22, y + 66);
    ctx.fillStyle = T.body; ctx.font = '500 14.5px ' + SANS;
    ctx.fillText(c.line1, x + 22, y + 98);
    ctx.fillStyle = T.muted;
    ctx.fillText(c.line2, x + 22, y + 122);

    roundRect(ctx, x + 22, y + 148, cw - 44, 50, 10);
    ctx.fillStyle = active ? softFill(accent) : T.cardSoft; ctx.fill();
    ctx.strokeStyle = active ? accent + '55' : T.border; ctx.lineWidth = 1; ctx.stroke();
    ctx.fillStyle = accent; ctx.font = '700 10.5px ' + MONO;
    ctx.fillText(c.pill_label, x + 36, y + 168);
    ctx.fillStyle = T.ink; ctx.font = '600 13.5px ' + SANS;
    ctx.fillText(c.pill_text, x + 36, y + 188);
  }});
}}

// =========================================================================
// LAYOUT 7: decision_tree
// =========================================================================
function renderDecisionTree(cycleT) {{
  const qNodes = SPEC.questions;
  const outcomes = SPEC.outcomes;

  const Q_POS = [
    {{ x: 140, y: 215, w: 460, h: 92 }},
    {{ x: 320, y: 392, w: 460, h: 92 }},
    {{ x: 480, y: 569, w: 460, h: 92 }},
  ];
  const O_POS = [
    {{ x: 70,  y: 774, w: 216, h: 162 }},
    {{ x: 311, y: 774, w: 216, h: 162 }},
    {{ x: 552, y: 774, w: 216, h: 162 }},
    {{ x: 793, y: 774, w: 216, h: 162 }},
  ];

  const pathIdx = Math.min(3, Math.floor(cycleT * 4));
  const localT = (cycleT * 4) % 1;

  const segs = {{
    q1_o1: {{ p0: {{x: 240, y: 307}}, p1: {{x: 178, y: 475}}, p2: {{x: 178, y: 600}}, p3: {{x: 178, y: 774}}, label: qNodes[0].yes_label || 'YES' }},
    q1_q2: {{ p0: {{x: 470, y: 307}}, p1: {{x: 520, y: 345}}, p2: {{x: 550, y: 352}}, p3: {{x: 550, y: 392}}, label: qNodes[0].no_label  || 'NO'  }},
    q2_o2: {{ p0: {{x: 430, y: 484}}, p1: {{x: 419, y: 575}}, p2: {{x: 419, y: 655}}, p3: {{x: 419, y: 774}}, label: qNodes[1].yes_label || 'YES' }},
    q2_q3: {{ p0: {{x: 640, y: 484}}, p1: {{x: 685, y: 520}}, p2: {{x: 710, y: 530}}, p3: {{x: 710, y: 569}}, label: qNodes[1].no_label  || 'NO'  }},
    q3_o3: {{ p0: {{x: 650, y: 661}}, p1: {{x: 660, y: 705}}, p2: {{x: 660, y: 730}}, p3: {{x: 660, y: 774}}, label: qNodes[2].yes_label || 'NO'  }},
    q3_o4: {{ p0: {{x: 840, y: 661}}, p1: {{x: 901, y: 705}}, p2: {{x: 901, y: 730}}, p3: {{x: 901, y: 774}}, label: qNodes[2].no_label  || 'YES' }},
  }};

  const activePaths = [['q1_o1'], ['q1_q2', 'q2_o2'], ['q1_q2', 'q2_q3', 'q3_o3'], ['q1_q2', 'q2_q3', 'q3_o4']];
  const curPath = activePaths[pathIdx];
  const activeColor = mapAccent(outcomes[pathIdx].accent);

  for (const [key, s] of Object.entries(segs)) {{
    const isAct = curPath.includes(key);
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(s.p0.x, s.p0.y);
    ctx.bezierCurveTo(s.p1.x, s.p1.y, s.p2.x, s.p2.y, s.p3.x, s.p3.y);
    ctx.strokeStyle = isAct ? activeColor : T.lineIdle;
    ctx.lineWidth = isAct ? 2.8 : 1.7;
    ctx.stroke();
    ctx.restore();

    const prev = bezierPoint(s.p0, s.p1, s.p2, s.p3, 0.94);
    drawArrowHead(s.p3.x, s.p3.y, Math.atan2(s.p3.y - prev.y, s.p3.x - prev.x), isAct ? activeColor : '#94a3b8');

    const mid = bezierPoint(s.p0, s.p1, s.p2, s.p3, 0.45);
    ctx.save();
    ctx.font = '700 11px ' + MONO;
    const tw = ctx.measureText(s.label).width;
    roundRect(ctx, mid.x - tw / 2 - 10, mid.y - 11, tw + 20, 22, 6);
    ctx.fillStyle = isAct ? softFill(activeColor) : '#ffffff'; ctx.fill();
    ctx.strokeStyle = isAct ? activeColor : T.borderStrong; ctx.lineWidth = 1.2; ctx.stroke();
    ctx.fillStyle = isAct ? activeColor : T.muted; ctx.textAlign = 'center';
    ctx.fillText(s.label, mid.x, mid.y + 4);
    ctx.restore();
  }}

  const segCount = curPath.length;
  const segPos = Math.min(segCount - 0.001, localT * segCount);
  const segIdx = Math.floor(segPos);
  const activeSeg = segs[curPath[segIdx]];
  const pkt = bezierPoint(activeSeg.p0, activeSeg.p1, activeSeg.p2, activeSeg.p3, segPos - segIdx);
  drawPacket(pkt.x, pkt.y, activeColor, 6.5);

  qNodes.forEach((q, i) => {{
    const p = Q_POS[i];
    const isHit = (i === 0) || (i === 1 && pathIdx >= 1) || (i === 2 && pathIdx >= 2);
    drawCardBase(p.x, p.y, p.w, p.h, 14, isHit, activeColor);
    ctx.fillStyle = isHit ? activeColor : T.muted;
    ctx.font = '700 11px ' + MONO;
    ctx.fillText(q.badge, p.x + 20, p.y + 28);
    ctx.fillStyle = T.ink;
    ctx.font = '700 19.5px ' + SANS;
    ctx.fillText(q.text, p.x + 20, p.y + 62);
  }});

  outcomes.forEach((o, i) => {{
    const p = O_POS[i];
    const accent = mapAccent(o.accent);
    const isWin = i === pathIdx && localT > 0.55;
    drawCardBase(p.x, p.y, p.w, p.h, 14, isWin, accent);
    roundRect(ctx, p.x + 16, p.y, p.w - 32, 3.5, 2);
    ctx.fillStyle = accent; ctx.fill();

    ctx.fillStyle = accent; ctx.font = '700 10.5px ' + MONO;
    ctx.fillText(o.badge, p.x + 16, p.y + 30);
    ctx.fillStyle = T.ink; ctx.font = '800 18px ' + SANS;
    ctx.fillText(o.title, p.x + 16, p.y + 60);
    ctx.fillStyle = T.body; ctx.font = '500 13px ' + SANS;
    ctx.fillText(o.line1, p.x + 16, p.y + 92);
    ctx.fillStyle = T.muted;
    ctx.fillText(o.line2, p.x + 16, p.y + 114);
    ctx.fillStyle = accent; ctx.font = '700 11.5px ' + MONO;
    ctx.fillText(o.metric, p.x + 16, p.y + 144);
  }});
}}

// =========================================================================
// LAYOUT 8: maturity_ladder
// =========================================================================
function renderMaturityLadder(cycleT) {{
  const levels = SPEC.levels, N = levels.length;
  const activeIdx = Math.min(N - 1, Math.floor(cycleT * N));
  const cardW = 560, cardH = 114;
  const coords = levels.map((lv, i) => ({{ x: 70 + i * 95, y: 800 - i * 140 }}));

  ctx.save();
  ctx.beginPath();
  ctx.moveTo(coords[0].x + 28, coords[0].y + cardH / 2);
  for (let i = 1; i < N; i++) ctx.lineTo(coords[i].x + 28, coords[i].y + cardH / 2);
  ctx.strokeStyle = 'rgba(37, 99, 235, 0.35)'; ctx.lineWidth = 2.5;
  ctx.setLineDash([6, 6]); ctx.lineDashOffset = -cycleT * 200;
  ctx.stroke();
  ctx.restore();

  const climbPos = cycleT * (N - 1);
  const seg = Math.min(N - 2, Math.floor(climbPos));
  const segT = climbPos - seg;
  drawPacket(
    coords[seg].x + 28 + (coords[seg + 1].x - coords[seg].x) * segT,
    coords[seg].y + cardH / 2 + (coords[seg + 1].y - coords[seg].y) * segT,
    mapAccent(levels[activeIdx].accent), 7
  );

  ctx.save();
  ctx.translate(42, 570);
  ctx.rotate(-Math.PI / 2);
  ctx.fillStyle = T.muted; ctx.font = '700 11.5px ' + MONO; ctx.textAlign = 'center';
  ctx.fillText('AUTONOMY & ENGINEERING LEVERAGE  →', 0, 0);
  ctx.restore();

  levels.forEach((lv, i) => {{
    const {{ x, y }} = coords[i];
    const accent = mapAccent(lv.accent);
    const active = i === activeIdx;
    drawCardBase(x, y, cardW, cardH, 14, active, accent);

    roundRect(ctx, x + 16, y + 20, 74, 74, 12);
    ctx.fillStyle = softFill(accent); ctx.fill();
    ctx.strokeStyle = accent + '44'; ctx.lineWidth = 1.2; ctx.stroke();

    ctx.textAlign = 'center';
    ctx.fillStyle = accent; ctx.font = '700 10.5px ' + MONO; ctx.fillText('LEVEL', x + 53, y + 46);
    ctx.fillStyle = T.ink; ctx.font = '900 28px ' + SANS; ctx.fillText(String(i + 1), x + 53, y + 78);
    ctx.textAlign = 'left';

    ctx.fillStyle = accent; ctx.font = '700 11px ' + MONO; ctx.fillText(lv.badge, x + 108, y + 32);
    ctx.fillStyle = T.ink; ctx.font = '800 21px ' + SANS; ctx.fillText(lv.title, x + 108, y + 62);
    ctx.fillStyle = T.muted; ctx.font = '500 13.5px ' + SANS; ctx.fillText(lv.detail, x + 108, y + 90);
  }});
}}

// =========================================================================
// MAIN LOOP
// =========================================================================
const DURATION_MS = 8000;
let startTime = null;

function drawCycle(cycleT) {{
  drawBackground();
  drawHeader();

  if (LAYOUT === 'pipeline_loop') renderPipelineLoop(cycleT);
  else if (LAYOUT === 'hub_and_spoke') renderHubAndSpoke(cycleT);
  else if (LAYOUT === 'split_comparison') renderSplitComparison(cycleT);
  else if (LAYOUT === 'concentric_rings') renderConcentricRings(cycleT);
  else if (LAYOUT === 'layered_stack') renderLayeredStack(cycleT);
  else if (LAYOUT === 'cheatsheet_grid') renderCheatsheetGrid(cycleT);
  else if (LAYOUT === 'decision_tree') renderDecisionTree(cycleT);
  else if (LAYOUT === 'maturity_ladder') renderMaturityLadder(cycleT);

  drawFooter();
}}

// =========================================================================
// BUILT-IN PURE-JS GIF89a ENCODER (Dirty-Rect Delta + 256-Color Palette)
// LinkedIn-ready: 1080x1080, 15fps x 8s = 120 frames, infinite loop, <5MB
// =========================================================================
function encodeGIF89a(framesCount, fps) {{
  const delayCs = Math.round(100 / fps); // centiseconds (7cs ~ 14.3fps / 6-7cs)
  const TRANSPARENT_IDX = 255;

  // 1. Sample 8 frames across the loop to build an optimal 255-color palette
  const colorCounts = new Map();
  for (let s = 0; s < 8; s++) {{
    drawCycle(s / 8);
    const data = ctx.getImageData(0, 0, W, H).data;
    for (let i = 0; i < data.length; i += 16) {{ // stride 4px for speed
      // Quantize slightly to 6-bit per channel (step 4) to pack crisp UI colors cleanly
      const r = data[i] & 0xfc;
      const g = data[i + 1] & 0xfc;
      const b = data[i + 2] & 0xfc;
      const key = (r << 16) | (g << 8) | b;
      colorCounts.set(key, (colorCounts.get(key) || 0) + 1);
    }}
  }}

  // Take top 255 most frequent colors (exact UI colors first!)
  const sorted = [...colorCounts.entries()].sort((a, b) => b[1] - a[1]).slice(0, 255);
  const palette = new Uint8Array(256 * 3);
  const palR = new Uint8Array(255);
  const palG = new Uint8Array(255);
  const palB = new Uint8Array(255);
  const palLen = sorted.length;
  for (let i = 0; i < palLen; i++) {{
    const k = sorted[i][0];
    const r = (k >> 16) & 255, g = (k >> 8) & 255, b = k & 255;
    palette[i * 3] = r; palette[i * 3 + 1] = g; palette[i * 3 + 2] = b;
    palR[i] = r; palG[i] = g; palB[i] = b;
  }}

  // Fast LUT (6-bit per channel -> 262,144 entries) caching nearest palette index
  const lut = new Int16Array(64 * 64 * 64).fill(-1);
  function mapColor(r, g, b) {{
    const key = ((r >> 2) << 12) | ((g >> 2) << 6) | (b >> 2);
    let idx = lut[key];
    if (idx !== -1) return idx;
    let best = 0, bestD = 1e9;
    for (let i = 0; i < palLen; i++) {{
      const dr = r - palR[i], dg = g - palG[i], db = b - palB[i];
      const d = dr * dr + dg * dg + db * db;
      if (d < bestD) {{ bestD = d; best = i; if (d === 0) break; }}
    }}
    lut[key] = best;
    return best;
  }}

  // Growable byte buffer
  let out = new Uint8Array(2 * 1024 * 1024);
  let pos = 0;
  function ensure(n) {{
    if (pos + n > out.length) {{
      const next = new Uint8Array(out.length * 2 + n);
      next.set(out);
      out = next;
    }}
  }}
  function wb(b) {{ ensure(1); out[pos++] = b; }}
  function w16(v) {{ ensure(2); out[pos++] = v & 255; out[pos++] = (v >> 8) & 255; }}
  function wstr(s) {{ ensure(s.length); for (let i = 0; i < s.length; i++) out[pos++] = s.charCodeAt(i); }}
  function wbytes(arr) {{ ensure(arr.length); out.set(arr, pos); pos += arr.length; }}

  // LZW encoder for 8-bit color indices (minCodeSize = 8)
  function writeLZW(indices) {{
    const minCodeSize = 8;
    const clearCode = 256;
    const eoiCode = 257;
    wb(minCodeSize);

    let sub = new Uint8Array(256);
    let subLen = 0;
    let bitBuf = 0, bitCnt = 0;

    function flushSub() {{
      if (subLen > 0) {{
        wb(subLen);
        wbytes(sub.subarray(0, subLen));
        subLen = 0;
      }}
    }}
    function emit(code, codeSize) {{
      bitBuf |= (code << bitCnt);
      bitCnt += codeSize;
      while (bitCnt >= 8) {{
        sub[subLen++] = bitBuf & 255;
        if (subLen === 255) flushSub();
        bitBuf >>= 8;
        bitCnt -= 8;
      }}
    }}

    // Flat hash table for LZW dictionary (size 8192)
    const HSIZE = 8192;
    const hKey = new Int32Array(HSIZE);
    const hVal = new Int16Array(HSIZE);
    hKey.fill(-1);

    let nextCode = 258;
    let codeSize = 9;
    emit(clearCode, codeSize);

    let prefix = indices[0];
    for (let i = 1; i < indices.length; i++) {{
      const k = indices[i];
      const combined = (prefix << 8) | k;
      let h = ((combined * 2654435761) >>> 19) & 8191;
      let found = -1;
      while (hKey[h] !== -1) {{
        if (hKey[h] === combined) {{ found = hVal[h]; break; }}
        h = (h + 1) & 8191;
      }}
      if (found !== -1) {{
        prefix = found;
      }} else {{
        emit(prefix, codeSize);
        if (nextCode < 4096) {{
          hKey[h] = combined;
          hVal[h] = nextCode++;
          if (nextCode > (1 << codeSize) && codeSize < 12) codeSize++;
        }} else {{
          emit(clearCode, codeSize);
          hKey.fill(-1);
          nextCode = 258;
          codeSize = 9;
        }}
        prefix = k;
      }}
    }}
    emit(prefix, codeSize);
    emit(eoiCode, codeSize);
    if (bitCnt > 0) {{
      sub[subLen++] = bitBuf & 255;
    }}
    flushSub();
    wb(0); // block terminator
  }}

  // GIF89a Header + Logical Screen Descriptor + Global Color Table (256 colors)
  wstr('GIF89a');
  w16(W); w16(H);
  wb(0xf7); // GCT flag=1, color res=7, sort=0, size=7 (256 entries)
  wb(0);    // bg color index
  wb(0);    // pixel aspect ratio
  wbytes(palette);

  // NETSCAPE2.0 Infinite Loop Application Extension
  wbytes([0x21, 0xff, 0x0b]);
  wstr('NETSCAPE2.0');
  wbytes([0x03, 0x01, 0x00, 0x00, 0x00]);

  let prevIndexed = null;
  const curIndexed = new Uint8Array(W * H);

  for (let f = 0; f < framesCount; f++) {{
    drawCycle(f / framesCount);
    const rgba = ctx.getImageData(0, 0, W, H).data;

    let minX = W, minY = H, maxX = -1, maxY = -1;
    for (let y = 0; y < H; y++) {{
      const rowOff = y * W;
      for (let x = 0; x < W; x++) {{
        const p = rowOff + x;
        const rOff = p * 4;
        const idx = mapColor(rgba[rOff], rgba[rOff + 1], rgba[rOff + 2]);
        curIndexed[p] = idx;
        if (!prevIndexed || prevIndexed[p] !== idx) {{
          if (x < minX) minX = x;
          if (x > maxX) maxX = x;
          if (y < minY) minY = y;
          if (y > maxY) maxY = y;
        }}
      }}
    }}

    // If frame is identical to previous, emit a 1x1 transparent frame
    if (maxX < minX) {{ minX = 0; minY = 0; maxX = 0; maxY = 0; }}
    const fw = maxX - minX + 1;
    const fh = maxY - minY + 1;

    // Graphic Control Extension (disposal=1 keep previous, transparent=1 on delta frames)
    const useTrans = prevIndexed !== null;
    wbytes([0x21, 0xf9, 0x04, useTrans ? 0x05 : 0x04]);
    w16(delayCs);
    wb(TRANSPARENT_IDX);
    wb(0x00);

    // Image Descriptor
    wb(0x2c);
    w16(minX); w16(minY); w16(fw); w16(fh);
    wb(0x00);

    const subPixels = new Uint8Array(fw * fh);
    for (let y = 0; y < fh; y++) {{
      const srcRow = (minY + y) * W + minX;
      const dstRow = y * fw;
      for (let x = 0; x < fw; x++) {{
        const c = curIndexed[srcRow + x];
        subPixels[dstRow + x] = (useTrans && prevIndexed[srcRow + x] === c) ? TRANSPARENT_IDX : c;
      }}
    }}
    writeLZW(subPixels);

    if (!prevIndexed) prevIndexed = new Uint8Array(W * H);
    prevIndexed.set(curIndexed);
  }}

  wb(0x3b); // GIF Trailer
  return out.subarray(0, pos);
}}

function renderFrame(now) {{
  if (startTime === null) startTime = now;
  const elapsed = Math.max(0, now - startTime);
  const headlessT = SPEC.preview_t !== undefined ? SPEC.preview_t : 0.58;
  const cycleT = document.body.classList.contains('headless')
    ? headlessT
    : Math.min(0.999999, (elapsed % DURATION_MS) / DURATION_MS);

  drawCycle(cycleT);

  if (!document.body.classList.contains('headless')) {{
    requestAnimationFrame(renderFrame);
  }}
}}

if (location.search.includes('export_gif=1')) {{
  document.body.classList.add('headless');
  const bytes = encodeGIF89a(120, 15);
  let bin = '';
  const chunk = 0x8000;
  for (let i = 0; i < bytes.length; i += chunk) {{
    bin += String.fromCharCode.apply(null, bytes.subarray(i, i + chunk));
  }}
  document.getElementById('gif-export-output').textContent = btoa(bin);
}} else {{
  requestAnimationFrame(renderFrame);
}}

document.getElementById('gifBtn').addEventListener('click', () => {{
  const btn = document.getElementById('gifBtn');
  btn.disabled = true;
  btn.textContent = 'Encoding 120-frame GIF...';
  setTimeout(() => {{
    const bytes = encodeGIF89a(120, 15);
    const blob = new Blob([bytes], {{ type: 'image/gif' }});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = SPEC.slug + '.gif';
    a.click();
    btn.disabled = false;
    btn.textContent = 'Download 8s Seamless GIF (.gif)';
  }}, 50);
}});

document.getElementById('recordBtn').addEventListener('click', () => {{
  const btn = document.getElementById('recordBtn');
  btn.disabled = true;
  btn.textContent = 'Recording 8s loop...';
  startTime = null;
  const stream = canvas.captureStream(60);
  const mime = MediaRecorder.isTypeSupported('video/webm;codecs=vp9') ? 'video/webm;codecs=vp9' : 'video/webm';
  const recorder = new MediaRecorder(stream, {{ mimeType: mime, videoBitsPerSecond: 6_000_000 }});
  const chunks = [];
  recorder.ondataavailable = e => {{ if (e.data.size > 0) chunks.push(e.data); }};
  recorder.onstop = () => {{
    const blob = new Blob(chunks, {{ type: mime }});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = SPEC.slug + '.webm';
    a.click();
    btn.disabled = false;
    btn.textContent = 'Record 8s Seamless Loop (.webm)';
  }};
  recorder.start();
  setTimeout(() => recorder.stop(), DURATION_MS);
}});

document.getElementById('pngBtn').addEventListener('click', () => {{
  const a = document.createElement('a');
  a.href = canvas.toDataURL('image/png');
  a.download = SPEC.slug + '.png';
  a.click();
}});
</script>
</body>
</html>
"""


def render_one(spec_path: Path, export_gif: bool = False):
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out_dir = spec_path.parent
    html_path = out_dir / f"{spec['slug']}.html"
    png_path = out_dir / f"{spec['slug']}.png"
    gif_path = out_dir / f"{spec['slug']}.gif"

    html_path.write_text(build_html(spec), encoding="utf-8")
    print(f"Wrote animated diagram: {html_path}")

    if os.path.exists(CHROME_BIN):
        cmd = [
            CHROME_BIN,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            "--user-data-dir=/tmp/chrome-headless-visuals",
            "--window-size=1080,1080",
            f"--screenshot={png_path}",
            f"file://{html_path}?headless=1",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and png_path.exists():
            print(f"Wrote 1080x1080 PNG:    {png_path}")
        else:
            print("Chrome screenshot warning:", res.stderr[:300])

        if export_gif:
            gif_cmd = [
                CHROME_BIN,
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu",
                "--user-data-dir=/tmp/chrome-headless-visuals",
                "--virtual-time-budget=20000",
                "--dump-dom",
                f"file://{html_path}?export_gif=1",
            ]
            gres = subprocess.run(gif_cmd, capture_output=True, text=True)
            m = re.search(r'<div id="gif-export-output"[^>]*>([A-Za-z0-9+/=]+)</div>', gres.stdout)
            if m:
                raw = base64.b64decode(m.group(1))
                gif_path.write_bytes(raw)
                mb = len(raw) / (1024 * 1024)
                print(f"Wrote LinkedIn GIF:     {gif_path} ({mb:.2f} MB, 120 frames @ 15fps)")
            else:
                print("GIF export failed:", gres.stderr[:400])


def main():
    args = sys.argv[1:]
    export_gif = "--gif" in args
    files = [a for a in args if a != "--gif"]
    if not files:
        print("Usage: python3 render_diagram.py [--gif] <spec.json> [more.json ...]")
        sys.exit(1)
    for arg in files:
        render_one(Path(arg).resolve(), export_gif=export_gif)


if __name__ == "__main__":
    main()
