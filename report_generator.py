import os
import json
from datetime import datetime
from typing import List, Dict, Tuple
from rich.console import Console
from rich.table import Table

console = Console()

def _ensure_reports_folder() -> str:
    os.makedirs("reports", exist_ok=True)
    return "reports"

def format_report_md(original: str, reconstructed: str, sources: List[Dict]) -> str:
    lines = []
    lines.append("--- RECONSTRUCTION REPORT ---
")
    lines.append("[Original Fragment]
")
    lines.append("> " + original.strip() + "
")
    lines.append("[AI-Reconstructed Text]
")
    lines.append("> " + reconstructed.strip() + "
")
    lines.append("[Contextual Sources]
")
    if not sources:
        lines.append("* (no sources found)
")
    else:
        for s in sources:
            title = s.get("title") or s.get("href")
            href = s.get("href")
            lines.append(f"* {title} — {href}")
    lines.append("")
    return "
".join(lines)

def print_preview(original: str, reconstructed: str, sources: List[Dict], confidence: float | None = None):
    console.rule("[bold]Project Chronos — Reconstruction Preview")
    if confidence is not None:
        console.print(f"[bold green]Model confidence:[/bold green] {confidence:.2f}")
    console.print("
[bold]Original:[/bold] " + original.strip())
    console.print("[bold]Reconstructed:[/bold] " + reconstructed.strip())

    tbl = Table(title="Top Context Sources", show_lines=False)
    tbl.add_column("#", justify="right")
    tbl.add_column("Title")
    tbl.add_column("URL")
    for i, s in enumerate(sources, 1):
        tbl.add_row(str(i), s.get("title") or "(no title)", s.get("href") or "")
    console.print(tbl)

def save_report(original: str, reconstructed: str, sources: List[Dict], extra: Dict | None = None) -> Tuple[str, str]:
    folder = _ensure_reports_folder()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base = os.path.join(folder, f"reconstruction_{timestamp}")

    md = format_report_md(original, reconstructed, sources)
    md_path = base + ".md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)

    if extra is not None:
        json_path = base + ".json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(extra, f, ensure_ascii=False, indent=2)
    else:
        json_path = ""

    return md_path, json_path
