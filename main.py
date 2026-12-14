"""The fridge light tells all: one line, 160 chars or fewer.

Candidates are assembled from a leftover, a guilty detail and a breakfast
scapegoat, then scored for specificity and punch; the best line is written
to /output/entry.txt (or printed when run locally).
"""
import os

LEFTovers = [
    ("your sister's leftover tiramisu", "with a fork you didn't even wash", "the dog you don't have"),
    ("the last slice of birthday cake", "straight off the serving plate", "your little brother"),
    ("your roommate's labeled pad thai", "while reading the label out loud", "the cat"),
    ("three cold dumplings from Sunday", "dipped in someone else's chili oil", "dad"),
    ("the good cheese for guests", "sliced with the butter knife", "the cleaning lady"),
    ("your dad's labeled leftovers", "standing in my light like a raccoon", "your sister"),
]
OPENERS = ["3:07 a.m. I watched you eat", "It's 3 a.m. and I saw everything: you ate", "3:12 a.m. — yes, I was on. You ate"]
CLOSERS = [
    "and at breakfast I'm letting her blame {blame}.",
    "and tomorrow I'm watching {blame} take the fall.",
    "so at breakfast, {blame} is getting blamed. Again.",
]


def candidates():
    for opener in OPENERS:
        for leftover, detail, blame in LEFTovers:
            for closer in CLOSERS:
                line = f"{opener} {leftover} {detail}, {closer.format(blame=blame)}"
                if len(line) <= 160:
                    yield line


def score(line: str) -> float:
    # Specific beats generic: reward concrete nouns and a tight length.
    concrete = sum(w in line for w in ["tiramisu", "dumplings", "cheese", "pad thai", "cake",
                                       "fork", "label", "knife", "plate", "oil"])
    blame = any(w in line for w in ["dog", "cat", "brother", "dad", "cleaning lady"])
    return concrete * 2 + blame * 3 - abs(150 - len(line)) / 25


def best_line() -> str:
    return max(candidates(), key=score)


def main() -> None:
    line = best_line()
    assert len(line) <= 160
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        print(line)


if __name__ == "__main__":
    main()
