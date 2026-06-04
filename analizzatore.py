import argparse
from pathlib import Path

from src.analyzer import analyze_text, summarize_text_statistics
from src.parser import load_text
from src.report import format_csv, format_json, format_table


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analizzatore di testi per romanzi: analisi stile, leggibilità e coerenza."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="File di testo da analizzare. Usa '-' o ometti per leggere da stdin.",
        default="-",
    )
    parser.add_argument("--output", "-o", help="File di output per il report.")
    parser.add_argument(
        "--format",
        "-f",
        choices=["text", "json", "csv"],
        default="text",
        help="Formato del report in output.",
    )
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Includi statistiche di riepilogo aggiuntive come rapporto parole uniche.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source = None if args.input == "-" else args.input
    text = load_text(source)

    metrics = analyze_text(text)
    if args.summary:
        metrics = summarize_text_statistics(text)

    if args.format == "json":
        report = format_json(metrics)
    elif args.format == "csv":
        report = format_csv(metrics)
    else:
        report = format_table(metrics)

    if args.output:
        output_path = Path(args.output)
        output_path.write_text(report, encoding="utf-8")
        print(f"Report scritto in: {output_path}")
    else:
        print(report)


if __name__ == "__main__":
    main()
