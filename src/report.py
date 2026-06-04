import json
from typing import Dict, List, Tuple


def format_table(metrics: Dict[str, object]) -> str:
    lines: List[str] = ["Text analysis report", "===================", ""]
    fields = [
        ("Characters", metrics.get("characters")),
        ("Words", metrics.get("words")),
        ("Unique words", metrics.get("unique_words")),
        ("Sentences", metrics.get("sentences")),
        ("Paragraphs", metrics.get("paragraphs")),
        ("Average words per sentence", metrics.get("average_words_per_sentence")),
        ("Average word length", metrics.get("average_word_length")),
        ("Flesch reading ease", metrics.get("flesch_reading_ease")),
        ("Flesch-Kincaid grade", metrics.get("flesch_kincaid_grade")),
        ("Gunning Fog index", metrics.get("gunning_fog_index")),
        ("Unique word ratio", metrics.get("unique_word_ratio")),
        ("Top repeated words", metrics.get("top_repeated_words")),
        ("Adverbs count", metrics.get("adverbs_count")),
        ("Passive constructions count", metrics.get("passive_constructions_count")),
        ("Weak words count", metrics.get("weak_words_count")),
        ("Clichés found", metrics.get("cliches")),
    ]

    for label, value in fields:
        if value is None:
            lines.append(f"- {label}: N/A")
        elif isinstance(value, list):
            if not value:
                lines.append(f"- {label}: none")
            else:
                lines.append(f"- {label}: {value}")
        else:
            lines.append(f"- {label}: {value}")

    lines.append("")
    lines.append("Recommendations:")
    if metrics.get("weak_words_count", 0):
        lines.append(f"- Consider reducing weak words ({metrics['weak_words_count']}).")
    if metrics.get("passive_constructions_count", 0):
        lines.append(f"- Review passive constructions ({metrics['passive_constructions_count']}).")
    if metrics.get("cliches"):
        lines.append(f"- Replace clichés where possible: {metrics['cliches']}")
    if metrics.get("top_repeated_words"):
        repeated = [word for word, freq in metrics["top_repeated_words"] if freq > 3]
        if repeated:
            lines.append(f"- Consider varying repeated words: {repeated}")

    return "\n".join(lines)


def format_json(metrics: Dict[str, object]) -> str:
    return json.dumps(metrics, indent=2, ensure_ascii=False)


def format_csv(metrics: Dict[str, object]) -> str:
    header = ["metric","value"]
    rows = [header]
    for key, value in metrics.items():
        rows.append([key, str(value)])
    return "\n".join([",".join(row) for row in rows])
