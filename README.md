# 🕰️ Project Chronos: The AI Archeologist (Colab Edition)

**Project Chronos** is an AI-powered tool that reconstructs fragmented, slang-filled, or context-poor internet text from the early social web era (forums, MySpace, IMs, IRC, etc.).  
It uses **Google Gemini API** for intelligent text reconstruction and **DuckDuckGo Search** for contextual validation and source retrieval.

---

## 🚀 Features
- Expands old internet slang and abbreviations (e.g., “smh”, “ttyl”, “g2g”)
- Generates contextually accurate full messages  
- Provides confidence score and reasoning for each reconstruction  
- Suggests relevant search queries  
- Fetches supporting web sources for cultural context  
- Exports results to `.md` and `.json` report files  

---

## 🧠 How It Works
1. The user inputs a short, fragmented message.  
2. Gemini API reconstructs the full message, explains the reasoning, and suggests web queries.  
3. DuckDuckGo Search retrieves relevant context links.  
4. A reconstruction report is generated inside `/reports/` in both Markdown and JSON formats.  

---

## ⚙️ Setup & Usage

### 1️⃣ Run on Google Colab
1. Open the Colab notebook (`Project_Chronos_Colab.ipynb`).  
2. Run all cells in order.  
3. When prompted, enter **Gemini API key** (from [Google AI Studio](https://aistudio.google.com/app/apikey)).  
4. Type a text fragment (e.g., `smh at the top 8 drama. ppl need to chill. g2g, ttyl.`).  
5. The system will reconstruct the text and generate a report inside `/reports/`.

---

### 2️⃣ Local Setup (optional)
You can also run it locally:
```bash
git clone https://github.com/nagarjun622/Project_Chronos.git
cd Project_Chronos
pip install -r requirements.txt
python main.py


--- RECONSTRUCTION REPORT ---
Original Fragment: smh at the top 8 drama. ppl need to chill. g2g, ttyl.
Reconstructed Text: I'm shaking my head at the drama surrounding the top eight. People need to calm down. I have to go now, talk to you later.
Confidence: 0.98
Reasoning: The reconstruction expands common internet acronyms and clarifies the sentiment while preserving tone and meaning.
Sources:
 - https://genius.com/Jeremy-zucker-comethru-lyrics
 - https://blog.calm.com/blog/anxiety-tremors
Suggested Queries:
 - What does 'iykyk' stand for?
 - Reconstruct: 'idk tbh, seems sus'
 - What is 'top 8 drama'?
 - c u l8r


project_chronos/
│
├── gemini_api.py
├── main.py
├── prompts.py
├── report_generator.py
├── web_search.py
├── requirements.txt
├── README.md
└── reports/
    ├── reconstruction_*.md
    └── reconstruction_*.json


Credits

Built using:
Google Gemini API
DuckDuckGo Search
Rich Console
