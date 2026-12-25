import argparse
import json

SCORES = [
    ("Alice", 42),
    ("Bob", 7),
    ("Carol", 99),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="print scores as JSON")
    args = parser.parse_args()

    if args.json:
        data = [{"name": name, "score": score} for name, score in SCORES]
        print(json.dumps(data))
        return

    for name, score in SCORES:
        print(f"{name}: {score}")


if __name__ == "__main__":
    main()
