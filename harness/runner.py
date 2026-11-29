"""Minimal harness runner — Week 1 smoke-test path. Extended in Week 3."""
import argparse
import json
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--evalset", default="public_dev")
    parser.add_argument("--models", default="gpt5")
    parser.add_argument("--condition", default="c1")
    parser.add_argument("--mode", default="smoke")
    parser.add_argument("--freeze-tag", default=None)
    args = parser.parse_args()

    print(f"[kouka] smoke runner: evalset={args.evalset} models={args.models} condition={args.condition}")
    out_dir = Path("baselines/results") / args.models
    out_dir.mkdir(parents=True, exist_ok=True)
    scores = {"status": "smoke", "items": 0, "note": "Week 1 placeholder — implement full path in Week 3"}
    (out_dir / "scores.json").write_text(json.dumps(scores, indent=2))
    print(f"Wrote {out_dir / 'scores.json'}")

if __name__ == "__main__":
    main()
