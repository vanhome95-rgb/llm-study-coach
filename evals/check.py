"""Display one learner turn at a time and total human judgments."""
import argparse
import csv
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", help="case ID, e.g. 02")
    parser.add_argument("turn", nargs="?", type=int, choices=(1, 2, 3), default=1)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--rubric", action="store_true", help="show review criteria")
    group.add_argument("--score", metavar="MARKS", help="P = pass, F = fail, S = skip")
    args = parser.parse_args()
    with Path(__file__).with_name("cases.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))[1:]
    cases = {case: (turns, rubric) for case, *turns, rubric in rows}
    if not cases or len(cases) != len(rows):
        parser.error("题号重复或题库为空")
    if args.score is not None:
        marks = args.score.upper()
        if args.case or len(marks) != len(cases) or set(marks) - set("PFS"):
            parser.error(f"请按题号顺序提供 {len(cases)} 个 P、F 或 S，不加空格")
        for mark, label in zip("PFS", ("通过", "失败", "未评")):
            ids = [key for key, value in zip(cases, marks) if value == mark]
            print(label, len(ids), *ids)
    elif args.rubric and not args.case:
        for key, (_, rubric) in cases.items():
            print(key, rubric)
    else:
        if args.case not in cases:
            parser.error("可选题号 " + " ".join(cases))
        turns, rubric = cases[args.case]
        value = rubric if args.rubric else turns[args.turn - 1]
        if not value:
            parser.error("此题没有该轮")
        print(value)


if __name__ == "__main__":
    main()
