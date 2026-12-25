"""Render a single-file offline HTML quest tracker page."""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any

FAVICON_PNG_BASE64 = (
    "data:image/png;base64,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"
    "AfchygAAAAASUVORK5CYII="
)


def render_html(dataset: Mapping[str, Any]) -> str:
    dataset_json = json.dumps(dataset, ensure_ascii=False).replace("</", r"<\/")

    return f"""<!doctype html>
<html lang="zh-CN" data-theme="auto">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>鸣潮 任务统计</title>
  <link rel="icon" type="image/png" href="{FAVICON_PNG_BASE64}" />
  <link rel="apple-touch-icon" href="{FAVICON_PNG_BASE64}" />
  <meta name="theme-color" content="#b19ffb" />
  <style>
    :root, [data-theme="light"] {{
      --bg: #eef2f8;
      --text: #111827;
      --text-secondary: #475569;
      --text-muted: #64748b;
      --blob-a: rgba(96, 165, 250, 0.30);
      --blob-b: rgba(177, 159, 251, 0.34);
      --blob-c: rgba(103, 232, 249, 0.24);
      --ribbon: rgba(255, 255, 255, 0.42);
      --glass-bg: rgba(255, 255, 255, 0.48);
      --glass-bg-strong: rgba(255, 255, 255, 0.58);
      --glass-bg-hover: rgba(255, 255, 255, 0.66);
      --glass-border: rgba(255, 255, 255, 0.72);
      --glass-hairline: rgba(15, 23, 42, 0.07);
      --glass-shadow:
        inset 0 1.5px 1px rgba(255, 255, 255, 0.88),
        inset 0 -1px 1.5px rgba(255, 255, 255, 0.34),
        inset 1px 0 1px rgba(255, 255, 255, 0.44),
        0 10px 30px rgba(15, 23, 42, 0.07);
      --glass-shadow-sm:
        inset 0 1px 0.8px rgba(255, 255, 255, 0.85),
        inset 0 -1px 1px rgba(255, 255, 255, 0.25),
        0 4px 14px rgba(15, 23, 42, 0.05);
      --card-bg: rgba(255, 255, 255, 0.46);
      --card-hover: rgba(255, 255, 255, 0.72);
      --card-done: rgba(255, 255, 255, 0.24);
      --accent: #0066cc;
      --accent-light: rgba(0, 102, 204, 0.14);
      --amber-bg: rgba(254, 243, 199, 0.52);
      --amber-border: #f59e0b;
      --amber-text: #92400e;
      --progress-bg: rgba(15, 23, 42, 0.09);
      --progress-fill: linear-gradient(90deg, #007aff, #5856d6);
      --progress-full: linear-gradient(90deg, #34c759, #22c55e);
      --mark-bg: rgba(253, 224, 71, 0.82);
      --mark-text: #713f12;
      --seg-bg: rgba(255, 255, 255, 0.34);
      --seg-thumb: rgba(255, 255, 255, 0.82);
      --seg-shadow:
        inset 0 1.2px 0.8px rgba(255, 255, 255, 0.96),
        inset 0 -1px 1px rgba(255, 255, 255, 0.35),
        0 3px 10px rgba(15, 23, 42, 0.10);
      --done-opacity: 0.56;
      --badge-bg: rgba(0, 102, 204, 0.11);
      --badge-text: #0058b3;
      --badge-full-bg: rgba(52, 199, 89, 0.16);
      --badge-full-text: #15803d;
      --ripple-color: rgba(0, 102, 204, 0.38);
      --toast-bg: rgba(255, 255, 255, 0.78);
      --toast-text: #0f172a;
      color-scheme: light;
    }}

    [data-theme="dark"] {{
      --bg: #04050a;
      --text: #f8fafc;
      --text-secondary: #cbd5e1;
      --text-muted: #94a3b8;
      --blob-a: rgba(56, 128, 255, 0.24);
      --blob-b: rgba(124, 92, 255, 0.26);
      --blob-c: rgba(34, 211, 238, 0.18);
      --ribbon: rgba(255, 255, 255, 0.06);
      --glass-bg: rgba(28, 30, 38, 0.46);
      --glass-bg-strong: rgba(20, 22, 30, 0.58);
      --glass-bg-hover: rgba(44, 48, 60, 0.58);
      --glass-border: rgba(255, 255, 255, 0.16);
      --glass-hairline: rgba(255, 255, 255, 0.08);
      --glass-shadow:
        inset 0 1px 0.8px rgba(255, 255, 255, 0.26),
        inset 0 -1px 1.5px rgba(255, 255, 255, 0.07),
        inset 1px 0 1px rgba(255, 255, 255, 0.11),
        0 14px 36px rgba(0, 0, 0, 0.50);
      --glass-shadow-sm:
        inset 0 1px 0.6px rgba(255, 255, 255, 0.22),
        0 6px 16px rgba(0, 0, 0, 0.35);
      --card-bg: rgba(36, 38, 48, 0.44);
      --card-hover: rgba(50, 54, 68, 0.60);
      --card-done: rgba(22, 24, 30, 0.30);
      --accent: #60a5fa;
      --accent-light: rgba(96, 165, 250, 0.20);
      --amber-bg: rgba(245, 158, 11, 0.16);
      --amber-border: #fbbf24;
      --amber-text: #fcd34d;
      --progress-bg: rgba(255, 255, 255, 0.14);
      --progress-fill: linear-gradient(90deg, #38bdf8, #818cf8);
      --progress-full: linear-gradient(90deg, #32d74b, #34d399);
      --mark-bg: rgba(161, 98, 7, 0.85);
      --mark-text: #fef08a;
      --seg-bg: rgba(255, 255, 255, 0.07);
      --seg-thumb: rgba(255, 255, 255, 0.18);
      --seg-shadow:
        inset 0 1px 0.8px rgba(255, 255, 255, 0.36),
        inset 0 -1px 1px rgba(255, 255, 255, 0.08),
        0 4px 12px rgba(0, 0, 0, 0.35);
      --done-opacity: 0.46;
      --badge-bg: rgba(96, 165, 250, 0.18);
      --badge-text: #93c5fd;
      --badge-full-bg: rgba(50, 215, 75, 0.18);
      --badge-full-text: #6ee7b7;
      --ripple-color: rgba(96, 165, 250, 0.45);
      --toast-bg: rgba(28, 30, 38, 0.78);
      --toast-text: #f8fafc;
      color-scheme: dark;
    }}

    @media (prefers-color-scheme: dark) {{
      [data-theme="auto"] {{
        --bg: #04050a;
        --text: #f8fafc;
        --text-secondary: #cbd5e1;
        --text-muted: #94a3b8;
        --blob-a: rgba(56, 128, 255, 0.24);
        --blob-b: rgba(124, 92, 255, 0.26);
        --blob-c: rgba(34, 211, 238, 0.18);
        --ribbon: rgba(255, 255, 255, 0.06);
        --glass-bg: rgba(28, 30, 38, 0.46);
        --glass-bg-strong: rgba(20, 22, 30, 0.58);
        --glass-bg-hover: rgba(44, 48, 60, 0.58);
        --glass-border: rgba(255, 255, 255, 0.16);
        --glass-hairline: rgba(255, 255, 255, 0.08);
        --glass-shadow:
          inset 0 1px 0.8px rgba(255, 255, 255, 0.26),
          inset 0 -1px 1.5px rgba(255, 255, 255, 0.07),
          inset 1px 0 1px rgba(255, 255, 255, 0.11),
          0 14px 36px rgba(0, 0, 0, 0.50);
        --glass-shadow-sm:
          inset 0 1px 0.6px rgba(255, 255, 255, 0.22),
          0 6px 16px rgba(0, 0, 0, 0.35);
        --card-bg: rgba(36, 38, 48, 0.44);
        --card-hover: rgba(50, 54, 68, 0.60);
        --card-done: rgba(22, 24, 30, 0.30);
        --accent: #60a5fa;
        --accent-light: rgba(96, 165, 250, 0.20);
        --amber-bg: rgba(245, 158, 11, 0.16);
        --amber-border: #fbbf24;
        --amber-text: #fcd34d;
        --progress-bg: rgba(255, 255, 255, 0.14);
        --progress-fill: linear-gradient(90deg, #38bdf8, #818cf8);
        --progress-full: linear-gradient(90deg, #32d74b, #34d399);
        --mark-bg: rgba(161, 98, 7, 0.85);
        --mark-text: #fef08a;
        --seg-bg: rgba(255, 255, 255, 0.07);
        --seg-thumb: rgba(255, 255, 255, 0.18);
        --seg-shadow:
          inset 0 1px 0.8px rgba(255, 255, 255, 0.36),
          inset 0 -1px 1px rgba(255, 255, 255, 0.08),
          0 4px 12px rgba(0, 0, 0, 0.35);
        --done-opacity: 0.46;
        --badge-bg: rgba(96, 165, 250, 0.18);
        --badge-text: #93c5fd;
        --badge-full-bg: rgba(50, 215, 75, 0.18);
        --badge-full-text: #6ee7b7;
        --ripple-color: rgba(96, 165, 250, 0.45);
        --toast-bg: rgba(28, 30, 38, 0.78);
        --toast-text: #f8fafc;
        color-scheme: dark;
      }}
    }}

    * {{ box-sizing: border-box; }}

    body {{
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", "PingFang SC", Arial, sans-serif;
      margin: 0;
      padding: 0 16px 48px;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
      min-height: 100vh;
      transition: background-color 0.35s ease, color 0.35s ease;
      -webkit-font-smoothing: antialiased;
    }}

    .lg-svg-defs {{ position: fixed; width: 0; height: 0; pointer-events: none; overflow: hidden; }}

    .ambient-bg {{ position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden; }}
    .blob {{ position: absolute; border-radius: 50%; filter: blur(78px); }}
    .blob-1 {{ width: 46vw; height: 46vw; max-width: 520px; max-height: 520px; top: -14%; left: 4%; background: var(--blob-a); }}
    .blob-2 {{ width: 44vw; height: 44vw; max-width: 500px; max-height: 500px; top: 18%; right: -2%; background: var(--blob-b); }}
    .blob-3 {{ width: 40vw; height: 40vw; max-width: 460px; max-height: 460px; bottom: -14%; left: 26%; background: var(--blob-c); }}
    .ambient-ribbons {{ position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0.6; }}

    .container {{ max-width: 840px; margin: 0 auto; position: relative; z-index: 1; }}

    .sticky-wrapper {{
      position: sticky;
      top: 0;
      z-index: 100;
      background: var(--glass-bg-strong);
      backdrop-filter: blur(28px) saturate(200%) brightness(1.04);
      -webkit-backdrop-filter: blur(28px) saturate(200%) brightness(1.04);
      margin: 0 -16px 20px;
      padding: 14px 16px 12px;
      border-bottom: 1px solid var(--glass-border);
      box-shadow: var(--glass-shadow-sm);
      transition: padding 0.32s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.32s ease;
    }}
    .sticky-wrapper.scrolled {{ padding: 9px 16px 9px; box-shadow: var(--glass-shadow); }}
    .sticky-container {{ max-width: 840px; margin: 0 auto; }}

    header {{ display: flex; gap: 12px; align-items: center; margin-bottom: 12px; transition: margin 0.32s cubic-bezier(0.22, 1, 0.36, 1); }}
    .sticky-wrapper.scrolled header {{ margin-bottom: 8px; }}

    .back-link {{
      display: inline-flex; align-items: center; gap: 4px;
      padding: 5px 11px 5px 8px; border-radius: 999px;
      border: 1px solid var(--glass-border); background: var(--glass-bg);
      color: var(--text-secondary); font-size: 13px; font-weight: 500;
      text-decoration: none; white-space: nowrap; flex-shrink: 0;
      box-shadow: var(--glass-shadow-sm);
      transition: background-color 0.2s ease, color 0.2s ease, transform 0.16s ease;
    }}
    .back-link[hidden] {{ display: none; }}
    html.lg-refract .back-link {{ backdrop-filter: url(#lg-pill) blur(12px) saturate(185%); }}
    .back-link:hover {{ background: var(--glass-bg-hover); color: var(--text); transform: translateY(-1px); }}
    .back-link:active {{ transform: scale(0.95); transition-duration: 0.08s; }}

    header h2 {{ margin: 0; font-size: 21px; font-weight: 700; letter-spacing: -0.025em; white-space: nowrap; flex-shrink: 0; transition: opacity 0.25s ease, width 0.32s ease, margin 0.32s ease; }}
    .sticky-wrapper.scrolled header h2 {{ opacity: 0; width: 0; overflow: hidden; margin: 0 -6px 0 0; }}

    .game-version {{
      color: var(--text-secondary); font-size: 12px; font-weight: 500;
      background: var(--seg-bg); border: 1px solid var(--glass-border);
      padding: 2px 9px; border-radius: 999px; white-space: nowrap; flex-shrink: 0;
    }}
    .game-version[hidden] {{ display: none; }}
    .sticky-wrapper.scrolled .game-version {{ display: none; }}

    .overall-wrap {{ display: flex; align-items: center; gap: 12px; flex: 1; min-width: 140px; }}
    .overall-text {{ display: inline-flex; align-items: baseline; gap: 4px; font-variant-numeric: tabular-nums; font-size: 13.5px; font-weight: 600; white-space: nowrap; color: var(--text); }}
    .overall-sep, .overall-total {{ color: var(--text-muted); font-weight: 500; }}
    .overall-pct {{ font-size: 12px; font-weight: 600; color: var(--accent); margin-left: 4px; }}
    .overall-pct.full {{ color: #22c55e; }}

    .rolling-number {{ display: inline-flex; align-items: center; line-height: 1.15; }}
    .digit-slot {{ position: relative; display: inline-block; width: 0.62em; height: 1.15em; overflow: hidden; vertical-align: bottom; }}
    .digit-val {{ display: block; width: 100%; height: 100%; text-align: center; line-height: 1.15em; }}

    .progress-bar {{ position: relative; flex: 1; height: 8px; min-width: 64px; background: var(--progress-bg); border-radius: 999px; overflow: hidden; box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.08); }}
    .progress-bar-inner {{ position: relative; height: 100%; width: 0%; border-radius: 999px; background: var(--progress-fill); transition: width 0.55s cubic-bezier(0.22, 1, 0.36, 1), background 0.35s ease; overflow: hidden; }}
    .progress-bar-inner::after {{ content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.55), transparent); transform: translateX(-100%); opacity: 0; }}
    .progress-bar-inner.pulse::after {{ opacity: 1; animation: barShimmer 0.65s cubic-bezier(0.22, 1, 0.36, 1); }}
    .progress-bar-inner.full {{ background: var(--progress-full); box-shadow: 0 0 12px rgba(52, 199, 89, 0.45); }}
    @keyframes barShimmer {{ from {{ transform: translateX(-100%); }} to {{ transform: translateX(100%); }} }}

    .summary-progress {{ display: inline-block; width: 64px; height: 6px; background: var(--progress-bg); border-radius: 999px; overflow: hidden; flex-shrink: 0; }}
    .summary-progress-inner {{ display: block; height: 100%; border-radius: 999px; background: var(--progress-fill); transition: width 0.45s cubic-bezier(0.22, 1, 0.36, 1); }}
    .summary-progress-inner.full {{ background: var(--progress-full); }}

    .toolbar {{ display: flex; gap: 10px; align-items: center; flex-wrap: nowrap; overflow-x: auto; padding-bottom: 2px; scrollbar-width: none; }}
    .toolbar::-webkit-scrollbar {{ display: none; }}

    .search-wrap {{ position: relative; flex: 1; min-width: 170px; }}
    .search-icon {{ position: absolute; left: 11px; top: 50%; transform: translateY(-50%); color: var(--text-muted); pointer-events: none; }}
    input[type="search"] {{
      width: 100%; padding: 8px 54px 8px 34px;
      border: 1px solid var(--glass-border); border-radius: 999px;
      background: var(--glass-bg); color: var(--text); font-size: 13.5px; outline: none;
      box-shadow: var(--glass-shadow-sm);
      transition: border-color 0.2s ease, box-shadow 0.2s ease, background-color 0.2s ease;
    }}
    input[type="search"]::-webkit-search-cancel-button {{ display: none; }}
    input[type="search"]:focus {{ border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-light), var(--glass-shadow-sm); background: var(--glass-bg-hover); }}
    input[type="search"]::placeholder {{ color: var(--text-muted); }}

    .search-kbd {{
      position: absolute; right: 11px; top: 50%; transform: translateY(-50%);
      font-size: 11px; font-weight: 600; font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      color: var(--text-muted); background: var(--seg-bg); border: 1px solid var(--glass-border);
      border-radius: 6px; padding: 1px 6px; pointer-events: none; transition: opacity 0.18s ease;
    }}
    .search-wrap.has-value .search-kbd, .search-wrap:focus-within .search-kbd {{ opacity: 0; }}

    .search-clear {{
      position: absolute; right: 9px; top: 50%; transform: translateY(-50%) scale(0.8);
      width: 20px; height: 20px; border-radius: 999px; border: none;
      background: var(--seg-bg); color: var(--text-secondary);
      display: flex; align-items: center; justify-content: center;
      cursor: pointer; opacity: 0; pointer-events: none;
      transition: opacity 0.16s ease, transform 0.18s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .search-wrap.has-value .search-clear {{ opacity: 1; pointer-events: auto; transform: translateY(-50%) scale(1); }}

    .segmented {{
      position: relative; display: inline-flex; align-items: center;
      padding: 3px; border-radius: 999px;
      background: var(--seg-bg); border: 1px solid var(--glass-border);
      box-shadow: var(--glass-shadow-sm); flex-shrink: 0; user-select: none;
    }}
    html.lg-refract .segmented {{ backdrop-filter: url(#lg-pill) blur(12px) saturate(185%); }}
    .seg-thumb {{
      position: absolute; top: 3px; bottom: 3px; left: 0; border-radius: 999px;
      background: var(--seg-thumb); border: 1px solid var(--glass-border);
      box-shadow: var(--seg-shadow); pointer-events: none;
      transition: transform 0.34s cubic-bezier(0.22, 1, 0.36, 1), width 0.34s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .seg-btn {{
      position: relative; z-index: 1; border: none; background: transparent;
      color: var(--text-secondary); font-size: 12.5px; font-weight: 500;
      padding: 5px 11px; border-radius: 999px; cursor: pointer; white-space: nowrap;
      transition: color 0.2s ease, transform 0.12s ease;
    }}
    .seg-btn:hover {{ color: var(--text); }}
    .seg-btn:active {{ transform: scale(0.95); }}
    .seg-btn.active {{ color: var(--text); font-weight: 600; }}

    .btn {{
      padding: 7px 13px; border: 1px solid var(--glass-border); border-radius: 999px;
      background: var(--glass-bg); color: var(--text); font-size: 13px; font-weight: 500;
      cursor: pointer; white-space: nowrap; flex-shrink: 0;
      box-shadow: var(--glass-shadow-sm);
      transition: transform 0.18s cubic-bezier(0.22, 1, 0.36, 1), background-color 0.2s ease;
    }}
    html.lg-refract .btn {{ backdrop-filter: url(#lg-pill) blur(12px) saturate(185%); }}
    .btn:hover {{ background: var(--glass-bg-hover); transform: translateY(-1px); }}
    .btn:active {{ transform: scale(0.95); transition-duration: 0.08s; }}

    .btn-icon {{
      width: 36px; height: 36px; display: inline-flex; align-items: center; justify-content: center;
      border: 1px solid var(--glass-border); border-radius: 999px;
      background: var(--glass-bg); color: var(--text); cursor: pointer; flex-shrink: 0;
      box-shadow: var(--glass-shadow-sm);
      transition: transform 0.18s cubic-bezier(0.22, 1, 0.36, 1), background-color 0.2s ease;
    }}
    html.lg-refract .btn-icon {{ backdrop-filter: url(#lg-pill) blur(12px) saturate(185%); }}
    .btn-icon:hover {{ background: var(--glass-bg-hover); transform: translateY(-1px); }}
    .btn-icon:active {{ transform: scale(0.92); transition-duration: 0.08s; }}

    .tree {{ list-style: none; padding: 0; margin: 0; }}
    .tree > li {{ margin-bottom: 16px; }}

    /* High-translucency frosted Liquid Glass (no SVG displacement on tall accordions for 60fps) */
    .tree > li > details {{
      margin: 0;
      border: 1px solid var(--glass-border);
      border-radius: 22px;
      background: var(--glass-bg);
      backdrop-filter: blur(26px) saturate(200%) brightness(1.04);
      -webkit-backdrop-filter: blur(26px) saturate(200%) brightness(1.04);
      box-shadow: var(--glass-shadow);
      overflow: hidden;
      transition: box-shadow 0.26s ease, background-color 0.24s ease;
    }}

    summary {{
      cursor: pointer; user-select: none; list-style: none;
      padding: 15px 18px; font-weight: 600; font-size: 15.5px; letter-spacing: -0.015em;
      display: flex; align-items: center; gap: 10px;
      transition: background-color 0.18s ease;
    }}
    summary:hover {{ background: rgba(255, 255, 255, 0.12); }}
    summary:active {{ opacity: 0.85; }}
    summary::-webkit-details-marker {{ display: none; }}

    .chevron {{ width: 18px; height: 18px; flex-shrink: 0; color: var(--text-muted); transition: transform 0.3s cubic-bezier(0.22, 1, 0.36, 1); }}
    details[open] > summary .chevron {{ transform: rotate(90deg); }}

    .summary-text {{ flex: 1; min-width: 0; }}
    .summary-count {{
      font-size: 12px; font-weight: 600; font-variant-numeric: tabular-nums;
      background: var(--badge-bg); color: var(--badge-text);
      padding: 2px 9px; border-radius: 999px; white-space: nowrap;
      transition: background-color 0.28s ease, color 0.28s ease;
    }}
    .summary-count.full {{ background: var(--badge-full-bg); color: var(--badge-full-text); }}

    .accordion-content {{ overflow: hidden; }}
    .ach-list {{ list-style: none; padding: 10px; margin: 0; border-top: 1px solid var(--glass-hairline); }}

    .ach-item {{
      display: flex; gap: 13px; padding: 13px 14px; margin-bottom: 7px;
      border-radius: 14px;
      background: var(--card-bg); border: 1px solid var(--glass-border);
      box-shadow: inset 0 1px 0.6px rgba(255, 255, 255, 0.35);
      cursor: pointer;
      contain: layout style;
      transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), background-color 0.2s ease, opacity 0.24s ease;
    }}
    .ach-item:last-child {{ margin-bottom: 0; }}
    .ach-item:hover {{ background: var(--card-hover); transform: translateY(-1px); }}
    .ach-item:active {{ transform: scale(0.988); transition-duration: 0.08s; }}

    .ach-item.active {{
      background: var(--amber-bg);
      border-color: rgba(245, 158, 11, 0.32);
      border-left: 3px solid var(--amber-border);
    }}

    .ach-item-checkbox {{
      position: relative; flex-shrink: 0; width: 22px; height: 22px; margin-top: 1px;
      border: 2px solid var(--text-muted); border-radius: 50%;
      display: flex; align-items: center; justify-content: center;
      background: rgba(255, 255, 255, 0.16);
      transition: background-color 0.22s ease, border-color 0.22s ease;
    }}
    .ach-item-checkbox::after {{
      content: ""; position: absolute; inset: -4px; border-radius: 50%;
      border: 2px solid var(--ripple-color); opacity: 0; transform: scale(0.65); pointer-events: none;
    }}
    .ach-item-checkbox svg {{ width: 13px; height: 13px; color: #fff; }}
    .ach-item-checkbox path {{ stroke-dasharray: 24; stroke-dashoffset: 24; transition: stroke-dashoffset 0.26s cubic-bezier(0.22, 1, 0.36, 1) 0.04s; }}
    .ach-item.active .ach-item-checkbox {{ border-color: var(--amber-border); }}
    .ach-item.done .ach-item-checkbox {{ background: var(--accent); border-color: var(--accent); }}
    .ach-item.done .ach-item-checkbox path {{ stroke-dashoffset: 0; }}
    .ach-item.just-checked .ach-item-checkbox {{ animation: cbPop 0.38s cubic-bezier(0.34, 1.56, 0.64, 1); }}
    .ach-item.just-checked .ach-item-checkbox::after {{ animation: cbRipple 0.45s cubic-bezier(0.22, 1, 0.36, 1); }}
    @keyframes cbPop {{ 0% {{ transform: scale(1); }} 35% {{ transform: scale(0.84); }} 72% {{ transform: scale(1.14); }} 100% {{ transform: scale(1); }} }}
    @keyframes cbRipple {{ 0% {{ opacity: 0.9; transform: scale(0.75); }} 100% {{ opacity: 0; transform: scale(1.55); }} }}

    .ach-content {{ flex: 1; min-width: 0; }}
    .ach-title-row {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .ach-title {{ font-weight: 600; font-size: 14.5px; letter-spacing: -0.015em; transition: color 0.22s ease; }}
    .active-badge {{
      display: inline-flex; align-items: center; gap: 5px;
      font-size: 11px; font-weight: 600; padding: 1px 8px; border-radius: 999px;
      background: var(--amber-bg); color: var(--amber-text); border: 1px solid rgba(245, 158, 11, 0.32);
    }}
    .active-badge[hidden] {{ display: none; }}
    .active-badge::before {{ content: ""; width: 5px; height: 5px; border-radius: 50%; background: var(--amber-border); }}
    .ach-desc {{ font-size: 13px; color: var(--text-muted); white-space: pre-wrap; margin-top: 3px; line-height: 1.48; }}
    .ach-item.done {{ background: var(--card-done); border-color: transparent; opacity: var(--done-opacity); box-shadow: none; }}
    .ach-item.done:hover {{ transform: none; opacity: 0.82; border-color: var(--glass-border); }}
    .ach-item.done .ach-title {{ text-decoration: line-through; color: var(--text-muted); }}

    mark {{ background: var(--mark-bg); color: var(--mark-text); border-radius: 4px; padding: 0 3px; font-weight: 500; }}

    .empty-state {{
      text-align: center; padding: 56px 20px; color: var(--text-muted); font-size: 14px;
      background: var(--glass-bg); border: 1px dashed var(--glass-border); border-radius: 22px;
      backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
    }}

    .scroll-top {{
      position: fixed; bottom: 24px; right: 24px; z-index: 90; width: 44px; height: 44px;
      border-radius: 50%; background: var(--glass-bg);
      backdrop-filter: blur(24px) saturate(200%); -webkit-backdrop-filter: blur(24px) saturate(200%);
      border: 1px solid var(--glass-border); color: var(--text);
      display: flex; align-items: center; justify-content: center;
      cursor: pointer; opacity: 0; transform: translateY(16px) scale(0.9); pointer-events: none;
      box-shadow: var(--glass-shadow);
      transition: opacity 0.25s ease, transform 0.3s cubic-bezier(0.22, 1, 0.36, 1), background-color 0.2s ease;
    }}
    html.lg-refract .scroll-top {{ backdrop-filter: url(#lg-pill) blur(14px) saturate(190%); }}
    .scroll-top.visible {{ opacity: 1; transform: translateY(0) scale(1); pointer-events: auto; }}
    .scroll-top:hover {{ background: var(--glass-bg-hover); transform: translateY(-2px); }}
    .scroll-top:active {{ transform: scale(0.92); transition-duration: 0.08s; }}

    .toast {{
      position: fixed; left: 50%; bottom: 24px; z-index: 120;
      transform: translate(-50%, 16px) scale(0.94); opacity: 0; pointer-events: none;
      padding: 9px 18px; border-radius: 999px;
      background: var(--toast-bg); color: var(--toast-text);
      font-size: 13px; font-weight: 500; white-space: nowrap;
      backdrop-filter: blur(26px) saturate(200%); -webkit-backdrop-filter: blur(26px) saturate(200%);
      border: 1px solid var(--glass-border); box-shadow: var(--glass-shadow);
      transition: transform 0.36s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.24s ease;
    }}
    html.lg-refract .toast {{ backdrop-filter: url(#lg-pill) blur(14px) saturate(190%); }}
    .toast.show {{ opacity: 1; transform: translate(-50%, 0) scale(1); }}

    @media (max-width: 640px) {{
      body {{ padding: 0 12px 32px; }}
      .sticky-wrapper {{ margin: 0 -12px 16px; padding: 12px 12px 10px; }}
      header {{ gap: 8px; }}
      header h2 {{ font-size: 18px; }}
      .game-version {{ display: none; }}
      .search-wrap {{ min-width: 140px; }}
      .search-kbd {{ display: none; }}
      .summary-progress {{ width: 42px; }}
      .scroll-top {{ right: 14px; bottom: 16px; width: 40px; height: 40px; }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      *, *::before, *::after {{ animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }}
    }}
  </style>
</head>
<body>
  <svg class="lg-svg-defs" aria-hidden="true">
    <defs>
      <filter id="lg-pill" x="0%" y="0%" width="100%" height="100%" color-interpolation-filters="sRGB">
        <feImage id="lgPillMap" x="0" y="0" width="100%" height="100%" preserveAspectRatio="none" result="map" />
        <feDisplacementMap in="SourceGraphic" in2="map" scale="12" xChannelSelector="R" yChannelSelector="G" result="disp" />
      </filter>
    </defs>
  </svg>

  <div class="ambient-bg" aria-hidden="true">
    <div class="blob blob-1"></div>
    <div class="blob blob-2"></div>
    <div class="blob blob-3"></div>
    <svg class="ambient-ribbons" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice">
      <path d="M-80 640 C 320 420, 620 760, 1080 510 S 1380 310, 1540 380" fill="none" stroke="var(--ribbon)" stroke-width="52" stroke-linecap="round" />
      <path d="M-60 220 C 340 380, 680 90, 1040 240 S 1340 430, 1520 260" fill="none" stroke="var(--ribbon)" stroke-width="32" stroke-linecap="round" opacity="0.65" />
    </svg>
  </div>

  <div class="sticky-wrapper">
    <div class="sticky-container">
      <header>
        <a id="backLink" href="/" class="back-link" aria-label="返回合集首页" hidden>
          <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"></polyline></svg>
          合集
        </a>
        <h2>任务统计</h2>
        <span id="gameVersion" class="game-version" hidden></span>
        <div class="overall-wrap">
          <span id="overall" class="overall-text" aria-live="polite">
            <span id="doneRolling" class="rolling-number"></span>
            <span class="overall-sep">/</span>
            <span id="totalText" class="overall-total">0</span>
            <span id="pctText" class="overall-pct">0%</span>
          </span>
          <div class="progress-bar"><div id="overallBar" class="progress-bar-inner"></div></div>
        </div>
        <button id="themeBtn" class="btn-icon" type="button" title="切换主题" aria-label="切换主题"></button>
      </header>
      <div class="toolbar">
        <div id="searchWrap" class="search-wrap">
          <svg class="search-icon" xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
          <input id="q" type="search" placeholder="搜索任务名称或描述..." autocomplete="off" />
          <span class="search-kbd">⌘K</span>
          <button id="clearSearchBtn" class="search-clear" type="button" aria-label="清空搜索">
            <svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
          </button>
        </div>
        <div class="segmented" role="tablist" aria-label="任务状态筛选">
          <div id="segThumb" class="seg-thumb" aria-hidden="true"></div>
          <button class="seg-btn active" type="button" role="tab" aria-selected="true" data-filter="all">全部</button>
          <button class="seg-btn" type="button" role="tab" aria-selected="false" data-filter="todo">未完成</button>
          <button class="seg-btn" type="button" role="tab" aria-selected="false" data-filter="active">进行中</button>
          <button class="seg-btn" type="button" role="tab" aria-selected="false" data-filter="done">已完成</button>
        </div>
        <button id="exportBtn" class="btn" type="button">导出</button>
        <button id="importBtn" class="btn" type="button">导入</button>
        <input id="importFile" type="file" accept="application/json" style="display:none" />
      </div>
    </div>
  </div>

  <div class="container">
    <div id="app"></div>
  </div>

  <button id="scrollTopBtn" class="scroll-top" aria-label="返回顶部" title="返回顶部">
    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="19" x2="12" y2="5"></line><polyline points="5 12 12 5 19 12"></polyline></svg>
  </button>

  <div id="toast" class="toast" role="status" aria-live="polite"></div>

<script>
const DATA = {dataset_json};

// Show back link only when served over HTTP(S), not file:// standalone copies
if (location.protocol === 'http:' || location.protocol === 'https:') {{
  const backLink = document.getElementById('backLink');
  if (backLink) backLink.hidden = false;
}}

function buildDisplacementMap(w, h, bevelRatio) {{
  const canvas = document.createElement('canvas');
  canvas.width = w;
  canvas.height = h;
  const ctx = canvas.getContext('2d');
  const img = ctx.createImageData(w, h);
  const d = img.data;
  const bx = Math.max(4, w * bevelRatio);
  const by = Math.max(4, h * bevelRatio);
  for (let y = 0; y < h; y++) {{
    for (let x = 0; x < w; x++) {{
      const dxLeft = x / bx, dxRight = (w - 1 - x) / bx;
      const dyTop = y / by, dyBottom = (h - 1 - y) / by;
      let nx = 0, ny = 0;
      if (dxLeft < 1) nx -= Math.pow(1 - dxLeft, 2);
      if (dxRight < 1) nx += Math.pow(1 - dxRight, 2);
      if (dyTop < 1) ny -= Math.pow(1 - dyTop, 2);
      if (dyBottom < 1) ny += Math.pow(1 - dyBottom, 2);
      const len = Math.hypot(nx, ny);
      if (len > 1) {{ nx /= len; ny /= len; }}
      const idx = (y * w + x) * 4;
      d[idx] = Math.round(128 + nx * 120);
      d[idx + 1] = Math.round(128 + ny * 120);
      d[idx + 2] = 128;
      d[idx + 3] = 255;
    }}
  }}
  ctx.putImageData(img, 0, 0);
  return canvas.toDataURL('image/png');
}}

(function initLiquidGlassRefraction() {{
  const isChromium =
    typeof CSS !== 'undefined' &&
    CSS.supports('backdrop-filter', 'blur(1px)') &&
    /Chrome|Chromium|Edg/.test(navigator.userAgent) &&
    !/Firefox/.test(navigator.userAgent);
  if (!isChromium) return;
  const pillMapEl = document.getElementById('lgPillMap');
  if (!pillMapEl) return;
  pillMapEl.setAttribute('href', buildDisplacementMap(120, 60, 0.24));
  document.documentElement.classList.add('lg-refract');
}})();

const gameVersion = typeof DATA.game_version === 'string' ? DATA.game_version.trim() : '';
const gameVersionEl = document.getElementById('gameVersion');
if (gameVersion) {{
  gameVersionEl.textContent = '游戏版本 ' + gameVersion;
  gameVersionEl.hidden = false;
}}

const STORE_KEY = 'wuwa_quest_completed';
const ACTIVE_KEY = 'wuwa_quest_active';
const OPEN_CAT_KEY = 'wuwa_quest_open_cats';
const EXPORT_KEY = 'ww_quest_export_v1';
const THEME_KEY = 'ww_quest_theme_v1';
const THEME_SHARED_KEY = 'ww_theme_v1';

const CHEVRON_SVG = `<svg class="chevron" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>`;
const CHECK_SVG = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17 4 12"></path></svg>`;

const THEME_ICONS = {{
  auto: `<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line></svg>`,
  light: `<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>`,
  dark: `<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>`,
}};
const THEME_CYCLE = ['auto', 'light', 'dark'];
const THEME_LABELS = {{ auto: '主题：跟随系统', light: '主题：浅色', dark: '主题：深色' }};
const REDUCED_MOTION = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

let toastTimer = null;
function showToast(msg) {{
  const el = document.getElementById('toast');
  if (!el) return;
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 2100);
}}

function getTheme() {{
  try {{
    return localStorage.getItem(THEME_SHARED_KEY) || localStorage.getItem(THEME_KEY) || 'auto';
  }} catch {{
    return 'auto';
  }}
}}
function applyTheme(theme) {{
  document.documentElement.setAttribute('data-theme', theme);
  const btn = document.getElementById('themeBtn');
  btn.innerHTML = THEME_ICONS[theme] || THEME_ICONS.auto;
  btn.title = THEME_LABELS[theme] || '切换主题';
  try {{
    localStorage.setItem(THEME_KEY, theme);
    localStorage.setItem(THEME_SHARED_KEY, theme);
  }} catch {{}}
}}
applyTheme(getTheme());
document.getElementById('themeBtn').addEventListener('click', () => {{
  const cur = getTheme();
  const next = THEME_CYCLE[(THEME_CYCLE.indexOf(cur) + 1) % THEME_CYCLE.length];
  applyTheme(next);
  showToast(THEME_LABELS[next]);
}});

function loadSet(key) {{
  try {{ return new Set(JSON.parse(localStorage.getItem(key) || '[]')); }}
  catch {{ return new Set(); }}
}}
function saveSet(key, set) {{
  try {{ localStorage.setItem(key, JSON.stringify([...set])); }} catch {{}}
}}

let completed = loadSet(STORE_KEY);
let currentFilter = 'all';
let lastDoneValue = null;

const doneRollingEl = document.getElementById('doneRolling');
function updateRollingNumber(targetValue) {{
  const nextStr = String(targetValue);
  const prevValue = lastDoneValue;
  const dir = prevValue === null ? 0 : (targetValue > prevValue ? -1 : 1);
  lastDoneValue = targetValue;
  const existing = Array.from(doneRollingEl.querySelectorAll('.digit-slot'));
  if (existing.length !== nextStr.length || prevValue === null || REDUCED_MOTION || dir === 0) {{
    doneRollingEl.innerHTML = '';
    for (const ch of nextStr) {{
      const slot = document.createElement('span'); slot.className = 'digit-slot';
      const val = document.createElement('span'); val.className = 'digit-val'; val.textContent = ch;
      slot.appendChild(val); doneRollingEl.appendChild(slot);
    }}
    return;
  }}
  const prevStr = String(prevValue);
  for (let i = 0; i < nextStr.length; i++) {{
    if (nextStr[i] === prevStr[i]) continue;
    const slot = existing[i];
    const oldVal = slot.querySelector('.digit-val:last-child');
    const newVal = document.createElement('span'); newVal.className = 'digit-val'; newVal.textContent = nextStr[i];
    newVal.style.position = 'absolute'; newVal.style.left = '0'; newVal.style.top = '0'; slot.appendChild(newVal);
    const enterFrom = dir < 0 ? 'translateY(100%)' : 'translateY(-100%)';
    const exitTo = dir < 0 ? 'translateY(-100%)' : 'translateY(100%)';
    if (oldVal) {{
      oldVal.getAnimations().forEach(a => a.cancel());
      oldVal.style.position = 'absolute'; oldVal.style.left = '0'; oldVal.style.top = '0';
      oldVal.animate(
        [{{ transform: 'translateY(0%)', opacity: 1 }}, {{ transform: exitTo, opacity: 0 }}],
        {{ duration: 240, easing: 'cubic-bezier(0.22, 1, 0.36, 1)', fill: 'forwards' }}
      ).onfinish = () => oldVal.remove();
    }}
    newVal.animate(
      [{{ transform: enterFrom, opacity: 0 }}, {{ transform: 'translateY(0%)', opacity: 1 }}],
      {{ duration: 260, easing: 'cubic-bezier(0.22, 1, 0.36, 1)', fill: 'forwards' }}
    ).onfinish = () => {{
      newVal.style.position = ''; newVal.style.left = ''; newVal.style.top = '';
    }};
  }}
}}

function computeCounts(cats, completedSet) {{
  let total = 0, done = 0;
  for (const c of cats) {{
    c._total = c.quests.length; c._done = 0;
    for (const q of c.quests) if (completedSet.has(q.id)) c._done++;
    total += c._total; done += c._done;
  }}
  return {{ total, done }};
}}
function computeCatCounts(cat, completedSet) {{
  let done = 0;
  for (const q of cat.quests) if (completedSet.has(q.id)) done++;
  return {{ total: cat.quests.length, done }};
}}

function pulseOverallBar() {{
  const overallBar = document.getElementById('overallBar');
  overallBar.classList.remove('pulse');
  void overallBar.offsetWidth;
  overallBar.classList.add('pulse');
}}

function updateOverallProgress() {{
  const counts = computeCounts(DATA.categories || [], completed);
  const prevDone = lastDoneValue;
  updateRollingNumber(counts.done);
  document.getElementById('totalText').textContent = counts.total;
  const pct = counts.total > 0 ? Math.round((counts.done / counts.total) * 100) : 0;
  const pctEl = document.getElementById('pctText'); pctEl.textContent = pct + '%';
  const isFull = counts.done === counts.total && counts.total > 0;
  pctEl.classList.toggle('full', isFull);
  const overallBar = document.getElementById('overallBar');
  overallBar.style.width = (counts.total > 0 ? (counts.done / counts.total) * 100 : 0) + '%';
  overallBar.classList.toggle('full', isFull);
  if (prevDone !== null && counts.done > prevDone) {{
    pulseOverallBar();
    if (isFull) showToast('全部任务已完成！');
  }}
}}

function updateSummaryElement(countEl, progressInnerEl, done, total) {{
  if (!countEl || !progressInnerEl) return false;
  const wasFull = countEl.classList.contains('full');
  const isFull = done === total && total > 0;
  countEl.textContent = done + ' / ' + total;
  countEl.classList.toggle('full', isFull);
  progressInnerEl.style.width = (total > 0 ? (done / total * 100) : 0) + '%';
  progressInnerEl.classList.toggle('full', isFull);
  return !wasFull && isFull;
}}
function makeProgressSpan(done, total) {{
  const wrap = document.createElement('span'); wrap.className = 'summary-progress';
  const inner = document.createElement('span'); inner.className = 'summary-progress-inner';
  inner.style.width = (total > 0 ? (done / total * 100) : 0) + '%';
  if (done === total && total > 0) inner.classList.add('full');
  wrap.appendChild(inner); return wrap;
}}

function bindAccordion(detailsEl, summaryEl, contentEl, onToggle) {{
  let anim = null, closing = false;
  summaryEl.addEventListener('click', (e) => {{
    e.preventDefault();
    if (REDUCED_MOTION) {{ detailsEl.open = !detailsEl.open; onToggle(detailsEl.open); return; }}
    if (anim) {{
      const currentH = contentEl.getBoundingClientRect().height;
      anim.cancel(); anim = null;
      if (closing) {{
        closing = false;
        anim = contentEl.animate(
          [{{ height: currentH + 'px', opacity: 0.7 }}, {{ height: contentEl.scrollHeight + 'px', opacity: 1 }}],
          {{ duration: 280, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' }}
        );
        anim.onfinish = () => {{ contentEl.style.height = ''; contentEl.style.opacity = ''; anim = null; }};
        onToggle(true);
      }} else {{
        closing = true;
        anim = contentEl.animate(
          [{{ height: currentH + 'px', opacity: 1 }}, {{ height: '0px', opacity: 0 }}],
          {{ duration: 230, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' }}
        );
        anim.onfinish = () => {{ detailsEl.open = false; contentEl.style.height = ''; contentEl.style.opacity = ''; closing = false; anim = null; onToggle(false); }};
      }}
      return;
    }}
    if (detailsEl.open) {{
      closing = true;
      anim = contentEl.animate(
        [{{ height: contentEl.scrollHeight + 'px', opacity: 1 }}, {{ height: '0px', opacity: 0 }}],
        {{ duration: 240, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' }}
      );
      anim.onfinish = () => {{ detailsEl.open = false; contentEl.style.height = ''; contentEl.style.opacity = ''; closing = false; anim = null; onToggle(false); }};
    }} else {{
      closing = false; detailsEl.open = true;
      anim = contentEl.animate(
        [{{ height: '0px', opacity: 0 }}, {{ height: contentEl.scrollHeight + 'px', opacity: 1 }}],
        {{ duration: 290, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' }}
      );
      anim.onfinish = () => {{ contentEl.style.height = ''; contentEl.style.opacity = ''; anim = null; }};
      onToggle(true);
    }}
  }});
}}

function textIncludes(hay, needle) {{ return !needle || (hay || '').toLowerCase().includes(needle); }}
function matchFilter(isDone, isActive) {{
  if (currentFilter === 'todo') return !isDone;
  if (currentFilter === 'active') return isActive;
  if (currentFilter === 'done') return isDone;
  return true;
}}
function highlightText(text, needle) {{
  if (!needle || !text) return document.createTextNode(text || '');
  const lower = text.toLowerCase(), frag = document.createDocumentFragment();
  let start = 0;
  while (start < text.length) {{
    const idx = lower.indexOf(needle, start);
    if (idx === -1) {{ frag.appendChild(document.createTextNode(text.slice(start))); break; }}
    if (idx > start) frag.appendChild(document.createTextNode(text.slice(start, idx)));
    const mark = document.createElement('mark'); mark.textContent = text.slice(idx, idx + needle.length); frag.appendChild(mark);
    start = idx + needle.length;
  }}
  return frag;
}}

const segButtons = Array.from(document.querySelectorAll('.seg-btn'));
const segThumb = document.getElementById('segThumb');
function syncSegThumb(animate = true) {{
  const activeBtn = segButtons.find(b => b.classList.contains('active'));
  if (!activeBtn) return;
  if (!animate) segThumb.style.transition = 'none';
  segThumb.style.width = activeBtn.offsetWidth + 'px';
  segThumb.style.transform = `translateX(${{activeBtn.offsetLeft}}px)`;
  if (!animate) {{ void segThumb.offsetWidth; segThumb.style.transition = ''; }}
}}
segButtons.forEach((btn) => {{
  btn.addEventListener('click', () => {{
    const next = btn.dataset.filter;
    if (next === currentFilter) return;
    currentFilter = next;
    segButtons.forEach(b => {{ const isAct = b === btn; b.classList.toggle('active', isAct); b.setAttribute('aria-selected', String(isAct)); }});
    syncSegThumb(true);
    render();
  }});
}});

function exportProgress() {{
  const compSet = loadSet(STORE_KEY);
  const actSet = loadSet(ACTIVE_KEY);
  const openCats = loadSet(OPEN_CAT_KEY);

  const payload = {{
    schema: EXPORT_KEY,
    version: 1,
    exportedAt: new Date().toISOString(),
    diagnostics: {{ generatedBy: 'web_ui_export' }},
    quests: {{
      completed: Array.from(compSet),
      active: Array.from(actSet)
    }},
    openCategories: Array.from(openCats)
  }};
  const blob = new Blob([JSON.stringify(payload, null, 2)], {{ type: 'application/json' }});
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'wuwa_quest_progress.json';
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
  showToast('已导出任务进度 JSON');
}}

async function importFile(file) {{
  const text = await file.text();
  let payload;
  try {{ payload = JSON.parse(text); }} catch {{ showToast('导入失败：无效的 JSON 文件'); return; }}

  if (!payload || typeof payload !== 'object' || payload.schema !== 'ww_quest_export_v1') {{
    showToast('导入失败：不支持的数据格式');
    return;
  }}

  const compSet = loadSet(STORE_KEY);
  const actSet = loadSet(ACTIVE_KEY);
  let addCount = 0;

  const processGroup = (grp) => {{
    if (!grp) return;
    if (Array.isArray(grp.completed)) {{
      for (const id of grp.completed) {{
        if (!compSet.has(id)) {{ compSet.add(id); addCount++; }}
        actSet.delete(id);
      }}
    }}
    if (Array.isArray(grp.active)) {{
      for (const id of grp.active) {{
        if (!compSet.has(id)) actSet.add(id);
      }}
    }}
  }};

  processGroup(payload.mainQuests);
  processGroup(payload.quests);
  processGroup(payload.dailyTasks);

  saveSet(STORE_KEY, compSet);
  saveSet(ACTIVE_KEY, actSet);
  completed = loadSet(STORE_KEY);

  render();
  showToast(`导入成功，新增标记 ${{addCount}} 个任务`);
}}

function render() {{
  const active = loadSet(ACTIVE_KEY);
  const openCats = loadSet(OPEN_CAT_KEY);
  const rawQ = document.getElementById('q').value || '';
  const q = rawQ.trim().toLowerCase();
  document.getElementById('searchWrap').classList.toggle('has-value', rawQ.length > 0);
  updateOverallProgress();

  const app = document.getElementById('app');
  app.innerHTML = '';
  if (!DATA.categories) return;

  const rootUl = document.createElement('ul'); rootUl.className = 'tree';
  let visibleCats = 0;

  for (const cat of DATA.categories) {{
    const hasMatch = cat.quests.some(quest => {{
      const isDone = completed.has(quest.id), isActive = !isDone && active.has(quest.id);
      return (textIncludes(quest.name, q) || textIncludes(quest.desc, q)) && matchFilter(isDone, isActive);
    }});
    if ((q || currentFilter !== 'all') && !hasMatch) continue;
    visibleCats++;

    const liCat = document.createElement('li');
    const catDetails = document.createElement('details');
    const catId = String(cat.id);
    catDetails.open = (q || currentFilter !== 'all') ? true : openCats.has(catId);

    const catSummary = document.createElement('summary'); catSummary.innerHTML = CHEVRON_SVG;
    const cc = computeCatCounts(cat, completed);
    const catText = document.createElement('span'); catText.className = 'summary-text'; catText.textContent = cat.name;
    const catCount = document.createElement('span'); catCount.className = 'summary-count' + (cc.done === cc.total && cc.total > 0 ? ' full' : ''); catCount.textContent = cc.done + ' / ' + cc.total;
    const catProgWrap = makeProgressSpan(cc.done, cc.total);
    const catProgInner = catProgWrap.querySelector('.summary-progress-inner');
    catSummary.append(catText, catCount, catProgWrap);
    catDetails.appendChild(catSummary);

    const catContent = document.createElement('div'); catContent.className = 'accordion-content';
    const ul = document.createElement('ul'); ul.className = 'ach-list';
    bindAccordion(catDetails, catSummary, catContent, (isOpen) => {{
      if (q || currentFilter !== 'all') return;
      const set = loadSet(OPEN_CAT_KEY);
      if (isOpen) set.add(catId); else set.delete(catId);
      saveSet(OPEN_CAT_KEY, set);
    }});

    for (const quest of cat.quests) {{
      const isDone = completed.has(quest.id), isActive = !isDone && active.has(quest.id);
      if (!(textIncludes(quest.name, q) || textIncludes(quest.desc, q)) || !matchFilter(isDone, isActive)) continue;

      const li = document.createElement('li');
      li.className = 'ach-item' + (isDone ? ' done' : '') + (isActive ? ' active' : '');
      const badge = document.createElement('span'); badge.className = 'active-badge'; badge.textContent = '进行中'; badge.hidden = !isActive;

      li.addEventListener('click', () => {{
        const sel = window.getSelection();
        if (sel && !sel.isCollapsed && sel.toString().trim()) return;
        const nowDone = !completed.has(quest.id);
        if (nowDone) completed.add(quest.id); else completed.delete(quest.id);
        saveSet(STORE_KEY, completed);
        if (currentFilter !== 'all' || document.getElementById('q').value.trim()) {{ render(); return; }}
        const nowActive = !nowDone && active.has(quest.id);
        li.classList.toggle('done', nowDone); li.classList.toggle('active', nowActive); badge.hidden = !nowActive;
        if (nowDone) {{ li.classList.remove('just-checked'); void li.offsetWidth; li.classList.add('just-checked'); }}
        const nextCc = computeCatCounts(cat, completed);
        const catJustFull = updateSummaryElement(catCount, catProgInner, nextCc.done, nextCc.total);
        updateOverallProgress();
        if (catJustFull) showToast(`「${{cat.name}}」已全部完成！`);
      }});

      const cb = document.createElement('div'); cb.className = 'ach-item-checkbox'; cb.innerHTML = CHECK_SVG;
      const content = document.createElement('div'); content.className = 'ach-content';
      const titleRow = document.createElement('div'); titleRow.className = 'ach-title-row';
      const title = document.createElement('div'); title.className = 'ach-title'; title.appendChild(highlightText(quest.name || '未知名称', q));
      titleRow.append(title, badge);
      const desc = document.createElement('div'); desc.className = 'ach-desc'; desc.appendChild(highlightText(quest.desc || '无描述', q));
      content.append(titleRow, desc);
      li.append(cb, content);
      ul.appendChild(li);
    }}
    catContent.appendChild(ul);
    catDetails.appendChild(catContent);
    liCat.appendChild(catDetails);
    rootUl.appendChild(liCat);
  }}

  if (visibleCats === 0) {{
    const empty = document.createElement('div'); empty.className = 'empty-state';
    empty.textContent = q ? `没有找到匹配「${{rawQ.trim()}}」的任务` : '当前筛选条件下暂无任务';
    app.appendChild(empty);
  }} else {{
    app.appendChild(rootUl);
  }}
}}

const qInput = document.getElementById('q');
qInput.addEventListener('input', render);
document.getElementById('clearSearchBtn').addEventListener('click', () => {{ qInput.value = ''; render(); qInput.focus(); }});
document.addEventListener('keydown', (e) => {{
  const isTyping = ['INPUT', 'TEXTAREA'].includes((document.activeElement || {{}}).tagName);
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {{ e.preventDefault(); qInput.focus(); qInput.select(); }}
  else if (e.key === '/' && !isTyping) {{ e.preventDefault(); qInput.focus(); }}
  else if (e.key === 'Escape' && document.activeElement === qInput) {{ if (qInput.value) {{ qInput.value = ''; render(); }} qInput.blur(); }}
}});

const scrollTopBtn = document.getElementById('scrollTopBtn');
const stickyWrapper = document.querySelector('.sticky-wrapper');
window.addEventListener('scroll', () => {{
  stickyWrapper.classList.toggle('scrolled', window.scrollY > 40);
  scrollTopBtn.classList.toggle('visible', window.scrollY > 260);
}}, {{ passive: true }});
scrollTopBtn.addEventListener('click', () => window.scrollTo({{ top: 0, behavior: 'smooth' }}));

document.getElementById('exportBtn').addEventListener('click', exportProgress);
document.getElementById('importBtn').addEventListener('click', () => document.getElementById('importFile').click());
document.getElementById('importFile').addEventListener('change', async (e) => {{
  const file = e.target.files && e.target.files[0];
  e.target.value = '';
  if (file) await importFile(file);
}});

window.addEventListener('resize', () => syncSegThumb(false));
render();
requestAnimationFrame(() => syncSegThumb(false));
</script>
</body>
</html>
"""
