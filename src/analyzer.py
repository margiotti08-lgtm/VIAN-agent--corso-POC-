import json
import re
from collections import Counter
from math import log2
from typing import Dict, List, Tuple

WORD_PATTERN = re.compile(r"\b[\w']+\b")
SENTENCE_PATTERN = re.compile(r"[.!?]+(?:\s+|$)")
PASSIVE_PATTERN = re.compile(
    r"\b(?:is|are|was|were|be|been|being|am|has been|have been|had been)\s+\w+ed\b",
    flags=re.IGNORECASE,
)
CICLICHE = [
    "all that glitters", "at the end of the day", "only time will tell",
    "think outside the box", "better late than never", "a blessing in disguise",
    "in the nick of time", "in the heat of the moment", "at the drop of a hat",
]
WEAK_WORDS = [
    "very", "really", "just", "maybe", "quite", "actually", "literally",
    "basically", "probably", "somewhat", "fairly", "a little",
]


def get_tokens(text: str) -> List[str]:
    return WORD_PATTERN.findall(text)


def count_characters(text: str) -> int:
    return len(text)


def count_words(text: str) -> int:
    return len(get_tokens(text))


def count_sentences(text: str) -> int:
    sentences = SENTENCE_PATTERN.findall(text)
    if sentences:
        return len(sentences)
    return 1 if text.strip() else 0


def count_paragraphs(text: str) -> int:
    paragraphs = [p for p in text.splitlines() if p.strip()]
    return len(paragraphs)


def unique_word_count(text: str) -> int:
    tokens = [token.lower() for token in get_tokens(text)]
    return len(set(tokens))


def average_words_per_sentence(text: str) -> float:
    sentences = count_sentences(text)
    if sentences == 0:
        return 0.0
    return count_words(text) / sentences


def average_word_length(text: str) -> float:
    tokens = get_tokens(text)
    if not tokens:
        return 0.0
    return sum(len(token) for token in tokens) / len(tokens)


def top_repeated_words(text: str, count: int = 10) -> List[Tuple[str, int]]:
    tokens = [token.lower() for token in get_tokens(text)]
    most_common = Counter(tokens).most_common(count)
    return [(word, frequency) for word, frequency in most_common if word.isalpha()]


def estimate_syllables(word: str) -> int:
    text = word.lower()
    if len(text) <= 3:
        return 1
    text = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", text)
    text = re.sub(r"^y", "", text)
    syllables = re.findall(r"[aeiouy]{1,2}", text)
    return max(1, len(syllables))


def total_syllables(text: str) -> int:
    return sum(estimate_syllables(token) for token in get_tokens(text))


def flesch_reading_ease(text: str) -> float:
    words = count_words(text)
    sentences = count_sentences(text)
    syllables = total_syllables(text)
    if words == 0 or sentences == 0:
        return 0.0
    return 206.835 - 1.015 * (words / sentences) - 84.6 * (syllables / words)


def flesch_kincaid_grade(text: str) -> float:
    words = count_words(text)
    sentences = count_sentences(text)
    syllables = total_syllables(text)
    if words == 0 or sentences == 0:
        return 0.0
    return 0.39 * (words / sentences) + 11.8 * (syllables / words) - 15.59


def gunning_fog_index(text: str) -> float:
    words = count_words(text)
    sentences = count_sentences(text)
    if words == 0 or sentences == 0:
        return 0.0
    complex_words = sum(1 for token in get_tokens(text) if estimate_syllables(token) >= 3)
    return 0.4 * ((words / sentences) + 100 * (complex_words / words))


def find_adverbs(text: str) -> List[str]:
    return [token for token in get_tokens(text) if token.lower().endswith("ly")]


def find_passive_constructions(text: str) -> List[str]:
    return PASSIVE_PATTERN.findall(text)


def find_weak_words(text: str) -> List[str]:
    tokens = [token.lower() for token in get_tokens(text)]
    return [token for token in tokens if token in WEAK_WORDS]


def find_cliches(text: str) -> List[str]:
    lower_text = text.lower()
    return [phrase for phrase in CICLICHE if phrase in lower_text]


def analyze_text(text: str) -> Dict[str, object]:
    words = count_words(text)
    sentences = count_sentences(text)
    paragraphs = count_paragraphs(text)
    unique_words = unique_word_count(text)
    adverbs = find_adverbs(text)
    passives = find_passive_constructions(text)
    weak_words = find_weak_words(text)
    cliches = find_cliches(text)
    repeated_words = top_repeated_words(text, count=10)

    return {
        "characters": count_characters(text),
        "words": words,
        "unique_words": unique_words,
        "sentences": sentences,
        "paragraphs": paragraphs,
        "average_words_per_sentence": round(average_words_per_sentence(text), 2),
        "average_word_length": round(average_word_length(text), 2),
        "flesch_reading_ease": round(flesch_reading_ease(text), 2),
        "flesch_kincaid_grade": round(flesch_kincaid_grade(text), 2),
        "gunning_fog_index": round(gunning_fog_index(text), 2),
        "top_repeated_words": repeated_words,
        "adverbs_count": len(adverbs),
        "passive_constructions_count": len(passives),
        "weak_words_count": len(weak_words),
        "cliches": cliches,
        "top_adverbs": Counter(adverbs).most_common(10),
        "top_weak_words": Counter(weak_words).most_common(10),
        "top_passive_constructions": Counter(passives).most_common(10),
    }


def summarize_text_statistics(text: str) -> Dict[str, object]:
    metrics = analyze_text(text)
    metrics["unique_word_ratio"] = round(metrics["unique_words"] / metrics["words"], 3) if metrics["words"] else 0.0
    return metrics
