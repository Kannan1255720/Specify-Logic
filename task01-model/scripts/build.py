"""Check inputs, build the truth table and test vectors, record validation."""
import csv, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BITS = ["reset", "enable", "input_a", "input_b", "expected_output"]

def check(rec):
    errors = [f"C1 missing {f}" for f in ["case_id"] + BITS if not (rec.get(f) or "").strip()]
    errors += [f"C2 {f}={rec[f]!r} not binary" for f in BITS
               if (rec.get(f) or "").strip() not in ("", "0", "1")]
    return errors

def model(r, e, a, b):
    return 0 if r or not e else a & b

def evaluate(rec):
    errors = check(rec)
    if errors:
        return "REJECTED: " + "; ".join(errors)
    return f"y={model(*(int(rec[f]) for f in BITS[:4]))}"

def write_csv(path, rows):
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

with open(ROOT / "input/practice-data.csv", newline="") as fh:
    data = list(csv.DictReader(fh))
bad = {r["case_id"]: check(r) for r in data if check(r)}
if bad:
    sys.exit(f"Input rejected: {bad}")

table, log = [], []
for r in data:
    y = model(*(int(r[f]) for f in BITS[:4]))
    ok = y == int(r["expected_output"])
    table.append({**r, "derived_output": y, "match": "Y" if ok else "N"})
    log.append(f"{r['case_id']} expected={r['expected_output']} observed={y} {'PASS' if ok else 'FAIL'}")
write_csv(ROOT / "work/truth_table.csv", table)

heads = list(table[0])
md = ["# Truth table", "", "`y_next = ~reset & enable & input_a & input_b` = Σm(7)", "",
      "| " + " | ".join(heads) + " |", "|" + "---|" * len(heads)]
md += ["| " + " | ".join(str(v) for v in row.values()) + " |" for row in table]
(ROOT / "work/truth_table.md").write_text("\n".join(md) + "\n", encoding="utf-8")

# one 5-bit word per row: reset, enable, a, b, expected
(ROOT / "work/vectors.mem").write_text("".join("".join(r[f] for f in BITS) + "\n" for r in data))

normal = dict(zip(["case_id"] + BITS, ["V01", "0", "1", "1", "1", "1"]))
cases = [("T01", "Normal input", normal, "y=1"),
         ("T02", "Missing input_b", {**normal, "input_b": ""}, "REJECTED: C1 missing input_b"),
         ("T03", "Constraint violation input_a=2", {**normal, "input_a": "2"},
          "REJECTED: C2 input_a='2' not binary")]
results = []
for tid, name, rec, expected in cases:
    seen = evaluate(rec)
    status = "PASS" if seen == expected else "FAIL"
    results.append({"test_id": tid, "test_case": name, "expected": expected, "observed": seen,
                    "pass_fail": status, "evidence": "results/model_log.txt"})
    log.append(f"VALIDATION {tid} input={rec} expected=[{expected}] observed=[{seen}] {status}")
write_csv(ROOT / "results/validation.csv", results)

failed = sum(line.endswith("FAIL") for line in log)
log.append(f"Summary: {len(log) - failed} PASS, {failed} FAIL")
(ROOT / "results/model_log.txt").write_text("\n".join(log) + "\n")
print(log[-1])
sys.exit(1 if failed else 0)
