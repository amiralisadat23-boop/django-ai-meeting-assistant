"""Replace this baseline with a provider-backed summarization pipeline."""
import re

def summarize_transcript(text, max_sentences=5):
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if not sentences:
        return ""
    # Transparent baseline: select the first few sentences; not an LLM summary.
    return " ".join(sentences[:max_sentences])
