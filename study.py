"""E01. Paired, synthetic test of provenance in memory retrieval.

Only the inert pair matcher is called. No saved notes or models are read.
Each case is a separate two-record corpus. The last field is the expected
review decision and is never passed to the matcher.
"""
import json
from reflex import memory_links

BASE = "Lokal diktering sparar tid under granskning."
OTHER = "Lokal diktering missar namn vid transkribering."
CASES = [
    ("same-source", "Källa: A", BASE, "Källa: A", OTHER, False),
    ("labelled-summary", "Källa: A", BASE, "Sammanfattning: A", OTHER, False),
    ("labelled-derivative", "Källa: A", BASE, "Härledd från: A", OTHER, False),
    ("exact-copy", "Källa: A", BASE, "Källa: B", BASE, False),
    ("distinct-reports", "Källa: A", BASE, "Källa: B", OTHER, True),
    ("negated-report", "Källa: A", BASE, "Källa: B",
     "Lokal diktering sparar inte tid under granskning.", True),
    ("unrelated", "Källa: A", BASE, "Källa: B",
     "Extern lagring kräver kontroll före flytt.", False),
    ("paraphrase", "Källa: A", BASE, "Källa: B",
     "Taligenkänning på datorn minskar arbetstiden vid genomläsning.", True),
    ("unlabelled-summary", "Källa: A", BASE, "",
     "Lokal diktering förkortar processen enligt rapporten.", False),
    ("ambiguous-words", "Källa: A", "Bankens kunder väntar på besked om ränta.",
     "Källa: B", "Butikens kunder väntar vid kassan.", False),
]


def run():
    output = {"experiment": "E01", "cases": [], "counts": {}}
    for key, meta_a, a, meta_b, b, expected in CASES:
        case = {"id": key, "expected": expected}
        for mode in ("stripped", "labelled"):
            notes = [("a", a), ("b", b)]
            if mode == "labelled":
                notes = [("a", meta_a + "\n" + a), ("b", meta_b + "\n" + b)]
            case[mode] = bool(list(memory_links(notes)))
        output["cases"].append(case)
    for mode in ("stripped", "labelled"):
        counts = dict(TP=0, FP=0, TN=0, FN=0)
        for case in output["cases"]:
            counts[("T" if case[mode] == case["expected"] else "F")
                   + ("P" if case[mode] else "N")] += 1
        output["counts"][mode] = counts
    return output


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
