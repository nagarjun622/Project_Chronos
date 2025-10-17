import os
from typing import List, Dict
from dotenv import load_dotenv
from duckduckgo_search import DDGS

load_dotenv()

MAX_RESULTS = int(os.getenv("MAX_SEARCH_RESULTS", 5))

def _unique(results: List[Dict], key: str = "href") -> List[Dict]:
    seen = set()
    out = []
    for r in results:
        k = r.get(key)
        if k and k not in seen:
            seen.add(k)
            out.append(r)
    return out

def search_web(base_query: str, extra_queries: List[str] | None = None, max_results: int = MAX_RESULTS) -> List[Dict]:
    ""Use DuckDuckGo web search (no API key) to fetch relevant links.
    Returns a list of dicts with: title, href, body
    ""
    queries = [base_query]
    if extra_queries:
        # favor short, distinct keyword sets
        queries.extend(q for q in extra_queries if q and len(q.split()) <= 8)

    combined: List[Dict] = []
    with DDGS() as ddgs:
        for q in queries[:4]:  # don't spam too many queries
            for r in ddgs.text(q, max_results=max_results):
                combined.append({
                    "title": r.get("title"),
                    "href": r.get("href"),
                    "body": r.get("body"),
                    "query": q,
                })

    # Deduplicate by URL
    combined = _unique(combined, key="href")

    # Heuristic: prefer results with informative snippets and well-known domains first
    def score(item: Dict) -> int:
        url = (item.get("href") or "").lower()
        body = item.get("body") or ""
        bonus = 0
        for dom in ("wikipedia.org", "dictionary.com", "urbandictionary.com", "britannica.com", "wiktionary.org"):
            if dom in url:
                bonus += 5
        bonus += min(len(body) // 80, 5)
        return bonus

    combined.sort(key=score, reverse=True)
    return combined[:max_results]
