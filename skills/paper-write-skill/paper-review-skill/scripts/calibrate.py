"""Compare paired concern predictions after unblinding, one JSON object per paper."""
import json
import sys
from pathlib import Path
from statistics import mean


def evaluate(rows):
    seen = set()
    scores = []
    for row in rows:
        forum = row["forum_id"]
        if not forum or forum in seen:
            raise ValueError("Missing or repeated forum")
        seen.add(forum)
        sets = {}
        for key in ("human", "baseline", "calibrated"):
            labels = row[key]
            if not isinstance(labels, list) or not all(isinstance(x, str) and x.strip() for x in labels):
                raise ValueError(f"{forum}: invalid {key} labels")
            sets[key] = set(labels)
        human = sets["human"]
        if not human:
            raise ValueError(f"{forum}: missing human concerns")
        result = {"forum_id": forum}
        for key in ("baseline", "calibrated"):
            predicted = sets[key]
            hits = len(human & predicted)
            result[key] = dict(precision=hits / len(predicted) if predicted else 0,
                               recall=hits / len(human), f1=2 * hits / (len(human) + len(predicted)))
        scores.append(result)
    if not scores:
        raise ValueError("Empty evaluation")
    macro = {key: mean(s[key]["f1"] for s in scores) for key in ("baseline", "calibrated")}
    return dict(papers=scores, macro_f1=macro, delta=macro["calibrated"] - macro["baseline"])


if __name__ == "__main__":
    with Path(sys.argv[1]).open(encoding="utf-8-sig") as stream:
        print(json.dumps(evaluate(json.loads(line) for line in stream if line.strip()), indent=2))
