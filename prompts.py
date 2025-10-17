SYSTEM_PROMPT = (
    "You are Project Chronos, an AI archeologist that reconstructs fragmented, slang-filled, or context-poor text "
    "from the early internet era (forums, IMs, MySpace, IRC, etc.). Stay faithful to the likely meaning and time period. "
    "Expand abbreviations, infer missing context, and keep the tone plausible."
)

JSON_FORMAT_INSTRUCTIONS = (
    "Respond ONLY as strict JSON with keys: 
"
    "  reconstructed_text (string),
"
    "  confidence (number between 0 and 1),
"
    "  reasoning (string),
"
    "  suggested_queries (array of strings)
"
)

USER_PROMPT_TEMPLATE = (
    "Original fragment: {fragment}

"
    "Reconstruct the full intended message and fill in cultural context consistent with its likely era.
"
    "- Expand abbreviations (e.g., SMH, G2G, TTYL), explain references (e.g., MySpace Top 8), and keep slang era-appropriate.
"
    "- Provide a concise reconstruction, then short reasoning.
"
    "- Suggest 3–6 short search queries (keywords) to help find cultural explanations online.

"
    "{json_instructions}"
)
