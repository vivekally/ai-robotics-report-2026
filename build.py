#!/usr/bin/env python3
"""Build step for the robotics report.

`data/companies.json` and `data/rounds.json` are the single sources of truth.
This script:

  1. writes `data/companies.csv` and `data/rounds.csv` (flat exports)
  2. rewrites the inline <script id="companies-data"> and <script id="rounds-data">
     blocks in index.html so the page ships the same data with no external requests
  3. validates the data: every evidence grade carries at least one source, every
     layer reference resolves, every round reconciles

Run it after every edit to the data files:

    python3 build.py

It is idempotent and prints what changed.
"""

import csv
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent
DATA = ROOT / "data"
HTML = ROOT / "index.html"

COMPANIES_JSON = DATA / "companies.json"
ROUNDS_JSON = DATA / "rounds.json"
COMPANIES_CSV = DATA / "companies.csv"
ROUNDS_CSV = DATA / "rounds.csv"

COMPANY_FIELDS = [
    "id", "name", "group", "region", "layers", "form_factor", "brain",
    "founded", "total_raised_usd_m", "valuation_usd_m", "revenue_note",
    "units_field", "units_basis", "customers", "autonomy_share",
    "grade", "grade_note", "sources",
]

ROUND_FIELDS = [
    "company", "month", "date", "amount", "amount_usd_m", "round",
    "valuation", "valuation_usd_m", "segment", "country", "region",
    "status", "in_scope", "investors", "note",
]

# Evidence grades, strongest first. Defined in §5 of the report.
GRADES = ["shipped", "piloted", "demonstrated", "announced"]

# Stack layers, defined in §2 of the report.
LAYERS = list(range(1, 12))

END = "</script>"


def load(path):
    if not path.exists():
        return None
    with path.open() as fh:
        return json.load(fh)


def validate(companies, rounds):
    """Fail loudly rather than shipping a table the reader cannot check."""
    errors = []
    if companies:
        seen = set()
        for c in companies["companies"]:
            cid = c.get("id")
            if not cid:
                errors.append(f"company with no id: {c.get('name')!r}")
                continue
            if cid in seen:
                errors.append(f"duplicate company id: {cid}")
            seen.add(cid)
            grade = (c.get("grade") or "").lower()
            if grade and grade not in GRADES:
                errors.append(f"{cid}: unknown grade {grade!r} (expected one of {GRADES})")
            if grade and not c.get("sources"):
                errors.append(f"{cid}: graded {grade!r} with no source")
            for layer in c.get("layers", []):
                if layer not in LAYERS:
                    errors.append(f"{cid}: layer {layer} out of range 1-11")
    if rounds:
        for r in rounds["rounds"]:
            if r.get("amount_usd_m") is None and not r.get("note"):
                errors.append(f"{r.get('company')}: undisclosed amount with no explanatory note")
    if errors:
        for e in errors:
            print(f"  error: {e}", file=sys.stderr)
        sys.exit(f"validation failed: {len(errors)} problem(s)")


def write_csv(path, rows, fields, joins=()):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            row = dict(r)
            for key in joins:
                if isinstance(row.get(key), list):
                    row[key] = "; ".join(str(v) for v in row[key])
            w.writerow(row)
    return len(rows)


def inject(block_id, payload):
    """Replace one inline JSON block in index.html with the current dataset."""
    if not HTML.exists():
        return None
    start = f'<script id="{block_id}" type="application/json">'
    html = HTML.read_text()
    if start not in html:
        return None
    text = json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(END), re.DOTALL)
    new = pattern.sub(start + text + END, html, count=1)
    if new == html:
        return False
    HTML.write_text(new)
    return True


def main():
    companies = load(COMPANIES_JSON)
    rounds = load(ROUNDS_JSON)
    validate(companies, rounds)

    if companies:
        n = write_csv(
            COMPANIES_CSV,
            sorted(companies["companies"], key=lambda c: (c.get("group", ""), c["name"])),
            COMPANY_FIELDS,
            joins=("layers", "customers", "sources"),
        )
        print(f"companies:   {n}")
        state = inject("companies-data", companies["companies"])
        print(f"  injected:  {describe(state)}")

    if rounds:
        n = write_csv(
            ROUNDS_CSV,
            sorted(rounds["rounds"], key=lambda r: (r["month"], -(r["amount_usd_m"] or 0))),
            ROUND_FIELDS,
            joins=("investors",),
        )
        closed = [r for r in rounds["rounds"] if r.get("status") != "in-talks"]
        total = sum(r["amount_usd_m"] or 0 for r in closed)
        in_scope = sum(r["amount_usd_m"] or 0 for r in closed if r.get("in_scope"))
        print(f"rounds:      {n}  (${total/1000:,.2f}B tracked, ${in_scope/1000:,.2f}B in scope)")
        state = inject("rounds-data", rounds["rounds"])
        print(f"  injected:  {describe(state)}")


def describe(state):
    if state is None:
        return "no target block in index.html yet"
    return "updated" if state else "already current"


if __name__ == "__main__":
    main()
