"""Run decision support without Django: python scripts/assess_near_miss.py case.json."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.near_miss_upgrade.decision import assess


def main():
    # Windows redirected pipes may default to cp1252; output is explicitly UTF-8.
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        decision = assess(json.loads(args.input.read_text(encoding='utf-8-sig')))
    except (OSError, ValueError) as exc:
        parser.exit(2, f'Invalid case: {exc}\n')
    print(json.dumps(decision.to_dict(), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
