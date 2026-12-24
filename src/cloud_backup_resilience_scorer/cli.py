"""CLI for Cloud Backup Resilience Scorer."""
import argparse, json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
try:
    from cloud_backup_resilience_scorer.core import analyze
except ImportError:  # direct file execution
    from core import analyze

DEMO = json.loads('[{"id": "db-prod", "backup_enabled": true, "immutable": true, "cross_region": true, "encrypted": true, "restore_test_days_ago": 30, "retention_days": 90}, {"id": "vm-legacy", "backup_enabled": false, "immutable": false, "cross_region": false, "encrypted": false, "restore_test_days_ago": 400, "retention_days": 7}]')

def main(argv=None):
    ap = argparse.ArgumentParser(description="Cloud Backup Resilience Scorer - Cyber Legends")
    ap.add_argument("input", nargs="?", help="JSON file: list of items (see examples/sample.json)")
    ap.add_argument("--demo", action="store_true", help="run with built-in demo data")
    ap.add_argument("--output", help="write JSON report to this file")
    args = ap.parse_args(argv)
    data = DEMO if (args.demo or not args.input) else json.loads(Path(args.input).read_text(encoding="utf-8"))
    text = json.dumps(analyze(data), indent=2)
    print(text)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
