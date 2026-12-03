"""
Generic Jupyter/Colab Notebook Screenshot & Clean Chart Extractor for OfficeCLI.
Renders 1-cell-per-run Google Colab-style PNG screenshots and extracts clean
300-DPI chart PNGs from any executed .ipynb file without hardcoded data.

Usage:
  python render_colab_cells.py --ipynb notebook.ipynb --out-dir ./output_assets --mode both
"""

import argparse
import base64
import html
import json
import os
import shutil
import subprocess
import tempfile
import numpy as np
from PIL import Image

DEFAULT_BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; padding: 0; background: #fff; font-family: "Roboto", "Segoe UI", Arial, sans-serif; color: #202124; }}
  .colab-topbar {{ display: flex; align-items: center; justify-content: space-between; background: #fff; border-bottom: 1px solid #dadce0; padding: 7px 14px; font-size: 12.5px; }}
  .colab-brand {{ display: flex; align-items: center; gap: 8px; font-weight: 500; color: #3c4043; }}
  .colab-logo {{ background: #f9ab00; color: #fff; font-weight: 700; font-size: 11px; padding: 2px 6px; border-radius: 4px; }}
  .colab-status {{ font-size: 11.5px; color: #137333; background: #e6f4ea; padding: 2px 9px; border-radius: 12px; font-weight: 500; }}
  .container {{ padding: 12px 16px 16px 16px; background: #f8f9fa; min-height: 100vh; }}
  .cell {{ background: #fff; border: 1px solid #dadce0; border-left: 3px solid #1a73e8; border-radius: 6px; overflow: hidden; }}
  .code-row {{ display: flex; background: #f7f7f7; border-bottom: 1px solid #ebebeb; }}
  .gutter {{ width: 46px; padding: 10px 6px; display: flex; flex-direction: column; align-items: center; gap: 4px; border-right: 1px solid #e8eaed; background: #f1f3f4; flex-shrink: 0; }}
  .play-btn {{ width: 22px; height: 22px; border-radius: 50%; background: #3c4043; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 10px; }}
  .exec-ok {{ font-size: 10px; color: #137333; font-weight: 700; }}
  pre.code {{ margin: 0; padding: 10px 14px; font-family: "Consolas", "Courier New", monospace; font-size: 12px; line-height: 1.45; color: #202124; white-space: pre-wrap; word-break: break-word; flex: 1; }}
  .output-area {{ padding: 10px 14px 12px 58px; background: #fff; }}
  pre.out-text {{ margin: 0 0 8px 0; font-family: "Consolas", "Courier New", monospace; font-size: 11.5px; line-height: 1.4; color: #3c4043; white-space: pre-wrap; }}
  .charts-grid img {{ max-width: 100%; max-height: 380px; width: auto; height: auto; border: 1px solid #eceff1; border-radius: 4px; }}
</style>
</head>
<body>
  <div class="colab-topbar">
    <div class="colab-brand"><span class="colab-logo">CO</span><span>{nb_name}</span></div>
    <div class="colab-status">&#10003; Connected (Python 3)</div>
  </div>
  <div class="container">
    <div class="cell">
      <div class="code-row">
        <div class="gutter"><div class="play-btn">&#9654;</div><div class="exec-ok">&#10003; [{cidx}]</div></div>
        <pre class="code">{code_txt}</pre>
      </div>
      {out_block}
    </div>
  </div>
</body>
</html>
"""


def find_browser() -> str:
    for path in DEFAULT_BROWSERS:
        if os.path.exists(path):
            return path
    for name in ("chrome", "msedge", "google-chrome", "chromium"):
        found = shutil.which(name)
        if found:
            return found
    raise FileNotFoundError("Chrome/Edge tidak ditemukan untuk rendering screenshot.")


def extract_text_output(cell: dict, max_lines: int = 18) -> str:
    parts = []
    for o in cell.get("outputs", []):
        ot = o.get("output_type")
        if ot == "stream":
            parts.append("".join(o.get("text", [])))
        elif ot in ("execute_result", "display_data"):
            tp = "".join(o.get("data", {}).get("text/plain", []))
            if tp and not tp.startswith("<Figure"):
                parts.append(tp)
    txt = "\n".join(p.strip("\n") for p in parts if p.strip())
    lines = txt.splitlines()
    if len(lines) > max_lines:
        lines = lines[:max_lines] + [f"... ({len(lines) - max_lines} baris lainnya)"]
    return "\n".join(lines)


def extract_pngs(cell: dict) -> list[str]:
    imgs = []
    for o in cell.get("outputs", []):
        data = o.get("data", {})
        if "image/png" in data:
            b64 = data["image/png"]
            if isinstance(b64, list):
                b64 = "".join(b64)
            imgs.append(b64.strip())
    return imgs


def process_notebook(ipynb_path: str, out_dir: str, mode: str = "both") -> None:
    with open(ipynb_path, "r", encoding="utf-8") as f:
        nb = json.load(f)

    nb_name = os.path.basename(ipynb_path)
    colab_dir = os.path.join(out_dir, "screenshots_colab")
    chart_dir = os.path.join(out_dir, "grafik_bersih")

    if mode in ("colab", "both"):
        os.makedirs(colab_dir, exist_ok=True)
        browser = find_browser()
    if mode in ("charts", "both"):
        os.makedirs(chart_dir, exist_ok=True)

    bg = np.array([248, 249, 250])
    chart_count = 0
    colab_count = 0

    with tempfile.TemporaryDirectory() as tmpdir:
        for idx, cell in enumerate(nb.get("cells", [])):
            if cell.get("cell_type") != "code":
                continue
            code_src = "".join(cell.get("source", [])).strip()
            text_out = extract_text_output(cell)
            png_b64_list = extract_pngs(cell)
            if not text_out and not png_b64_list:
                continue

            if mode in ("charts", "both") and png_b64_list:
                for b64 in png_b64_list:
                    chart_count += 1
                    chart_path = os.path.join(chart_dir, f"grafik_{chart_count:02d}_cell{idx}.png")
                    with open(chart_path, "wb") as cf:
                        cf.write(base64.b64decode(b64))
                    im = Image.open(chart_path)
                    im.save(chart_path, dpi=(300, 300))

            if mode in ("colab", "both"):
                colab_count += 1
                text_html = f'<pre class="out-text">{html.escape(text_out)}</pre>' if text_out else ""
                imgs_html = ""
                if png_b64_list:
                    tags = "".join(f'<img src="data:image/png;base64,{b}" />' for b in png_b64_list)
                    imgs_html = f'<div class="charts-grid">{tags}</div>'
                out_block = f'<div class="output-area">{text_html}{imgs_html}</div>'
                page_html = HTML_TEMPLATE.format(
                    nb_name=html.escape(nb_name),
                    cidx=idx,
                    code_txt=html.escape(code_src),
                    out_block=out_block,
                )
                html_path = os.path.join(tmpdir, f"cell_{idx}.html")
                png_path = os.path.join(colab_dir, f"run_{colab_count:02d}_cell{idx}.png")
                with open(html_path, "w", encoding="utf-8") as hf:
                    hf.write(page_html)

                subprocess.run(
                    [
                        browser,
                        "--headless=new",
                        "--disable-gpu",
                        "--hide-scrollbars",
                        "--window-size=1050,1800",
                        f"--screenshot={png_path}",
                        "file:///" + html_path.replace("\\", "/"),
                    ],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                im = Image.open(png_path).convert("RGB")
                arr = np.array(im)
                diff = np.abs(arr - bg).sum(axis=(1, 2))
                non_bg = np.where(diff > 50)[0]
                if len(non_bg) > 0:
                    last_y = min(arr.shape[0], int(non_bg[-1]) + 20)
                    im = im.crop((0, 0, arr.shape[1], last_y))
                im.save(png_path, dpi=(300, 300))

    print(f"Selesai: {colab_count} screenshot Colab, {chart_count} grafik bersih.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ekstrak screenshot 1x run Colab & grafik bersih dari .ipynb")
    parser.add_argument("--ipynb", required=True, help="Path ke file notebook .ipynb")
    parser.add_argument("--out-dir", required=True, help="Folder output untuk menyimpan gambar")
    parser.add_argument("--mode", choices=["colab", "charts", "both"], default="both")
    args = parser.parse_args()
    process_notebook(args.ipynb, args.out_dir, args.mode)
