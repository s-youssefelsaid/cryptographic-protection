"""Inspect the saved NSL-KDD predictions without installing TensorFlow."""

import argparse
import json
from pathlib import Path

NOTEBOOK = Path(__file__).parent / "notebooks" / "cryptographic-protection.ipynb"


def read_scores(path):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    for cell in notebook["cells"]:
        if "nbinsx=60" not in "".join(cell["source"]):
            continue
        for output in cell.get("outputs", []):
            html = "".join(output.get("data", {}).get("text/html", ""))
            if "Plotly.newPlot(" not in html:
                continue
            arguments = html.split("Plotly.newPlot(", 1)[1].split(",", 1)[1]
            traces, _ = json.JSONDecoder().raw_decode(arguments.lstrip())
            groups = [t["x"] for t in traces if t.get("type") == "histogram"]
            if len(groups) == 2 and all(groups):
                return groups[0], groups[1]
    raise ValueError("The notebook needs its saved two-class Plotly histogram.")


def counts(attacks, normal, cutoff):
    missed = sum(p > cutoff for p in attacks)
    false_alarms = sum(p <= cutoff for p in normal)
    return len(attacks) - missed, missed, false_alarms, len(normal) - false_alarms


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=float, default=0.5, help="Predict normal above this score (0 to 1).")
    args = parser.parse_args()
    if not 0 <= args.cutoff <= 1:
        parser.error("--cutoff must be between 0 and 1.")
    try:
        attacks, normal = read_scores(NOTEBOOK)
    except (OSError, KeyError, ValueError, IndexError) as error:
        parser.error(str(error))

    print(f"NSL-KDD | {len(attacks) + len(normal):,} held-out rows from KDDTrain+")
    print("The score estimates P(normal). Higher cutoffs flag more connections.")
    print(f"{'Cutoff':>8} {'Caught':>9} {'Missed':>9} {'False alarms':>14} {'Cleared':>9} {'Accuracy':>10}")
    for cutoff in sorted({0.25, 0.5, 0.75, args.cutoff}):
        caught, missed, alarms, cleared = counts(attacks, normal, cutoff)
        accuracy = (caught + cleared) / (len(attacks) + len(normal))
        marker = "  <-- selected" if cutoff == args.cutoff else ""
        print(f"{cutoff:8.4f} {caught:9,} {missed:9,} {alarms:14,} {cleared:9,} {accuracy:10.2%}{marker}")
    print("Explore the trade-off here. Select a deployment cutoff on separate validation data.")


if __name__ == "__main__":
    main()
