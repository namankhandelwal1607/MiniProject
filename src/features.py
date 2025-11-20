# src/features.py
import re
import nltk
from rapidfuzz.distance import Levenshtein
from nltk.util import ngrams
from nltk.tokenize import word_tokenize
from typing import Dict, List
from .config import FALSE_PHRASES

# Download tokenizer if not already available
nltk.download('punkt', quiet=True)


def clean_tokens(text: str) -> List[str]:
    """Tokenize and clean text (lowercase and alphabetic only)."""
    return [t.lower() for t in word_tokenize(text) if t.isalpha()]


def word_similarity_ratio(query: str, text: str) -> float:
    """
    Calculates word overlap ratio between query and text.
    Ratio = (common words) / (total unique words in query)
    """
    q_tokens = set(clean_tokens(query))
    t_tokens = set(clean_tokens(text))
    return len(q_tokens & t_tokens) / max(1, len(q_tokens))


def levenshtein_ratio(query: str, text: str) -> float:
    """
    Calculates normalized Levenshtein distance ratio between query and text.
    Ratio = (len(a) + len(b) - distance) / (len(a) + len(b))
    """
    a, b = query.lower(), text.lower()
    dist = Levenshtein.distance(a, b)
    return (len(a) + len(b) - dist) / max(1, len(a) + len(b))


def ngram_false_count(text: str) -> int:
    """
    Counts occurrences of known 'false' keyword phrases (1-, 2-, 3-grams)
    from the FALSE_PHRASES dictionary.
    """
    tokens = clean_tokens(text)
    counts = 0
    for n in (1, 2, 3):
        for g in ngrams(tokens, n):
            phrase = " ".join(g)
            if phrase in FALSE_PHRASES:
                counts += 1
    return counts


def extract_features(claim: str) -> Dict[str, float]:
    """
    Extracts all three key features used in the model:
      - Word similarity ratio
      - Levenshtein distance ratio
      - Sum of n-gram false keyword counts
    """
    # In your real system, you'd search the web and analyze multiple results.
    # For simplicity, we compute features relative to the claim itself.
    avg_word_sim = word_similarity_ratio(claim, claim)
    avg_ldr = levenshtein_ratio(claim, claim)
    sum_ngram = ngram_false_count(claim)

    return {
        "avg_word_sim": avg_word_sim,
        "avg_ldr": avg_ldr,
        "sum_ngram": sum_ngram
    }
