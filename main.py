import argparse
from typing import List, Dict
from gemini_api import reconstruct_text
from web_search import search_web
from report_generator import print_preview, save_report

def run(fragment: str):
    # 1) Reconstruct via Gemini
    data = reconstruct_text(fragment)
    reconstructed = data.get("reconstructed_text", "").strip()
    confidence = data.get("confidence")
    reasoning = data.get("reasoning", "").strip()
    suggested_queries: List[str] = data.get("suggested_queries", [])

    # 2) Web search
    sources: List[Dict] = search_web(reconstructed or fragment, extra_queries=suggested_queries)

    # 3) Preview to terminal
    print_preview(fragment, reconstructed, sources, confidence)

    # 4) Save markdown + optional JSON
    extra = {
        "original_fragment": fragment,
        "gemini": {
            "reconstructed_text": reconstructed,
            "confidence": confidence,
            "reasoning": reasoning,
            "suggested_queries": suggested_queries,
        },
        "sources": sources,
    }
    md_path, json_path = save_report(fragment, reconstructed, sources, extra)

    print(f"
Saved report: {md_path}")
    if json_path:
        print(f"Saved raw data: {json_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Project Chronos — Reconstruct and contextualize old internet fragments")
    parser.add_argument("fragment", type=str, nargs="?", help="Obscure / fragmented text to reconstruct (quote it)")
    args = parser.parse_args()

    if not args.fragment:
        # Friendly prompt if not passed as arg
        print("Enter the obscure / fragmented text (single line):")
        text = input("> ").strip()
    else:
        text = args.fragment

    if not text:
        raise SystemExit("No input provided.")

    run(text)
