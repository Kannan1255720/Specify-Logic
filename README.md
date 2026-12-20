[Uploading README.md…]()
# Task 01: Specify logic (VLSI Design Internship)

All data is **synthetic practice data**. No credentials or personal records.

## Result
`y_next = ~reset & enable & input_a & input_b` (Σm(7), registered, synchronous reset)

- Truth table: 16/16 rows match (`work/truth_table.md`)
- Validation: 3/3 cases pass (`results/validation.csv`)
- Simulation: 24/24 checks pass (`results/sim_log.txt`)
- Fault check: 3/3 deliberately wrong designs are caught (`results/fault_check.txt`)

## Workflow
`input/` (original) → check constraints → `work/` (truth table, test vectors) → simulate RTL → `results/`

No input file is changed. `derived_output` and `match` are added only in the working copy.

## Tools and reproduction
Python 3 and Icarus Verilog (tested with 12.0). From the project root:

    bash scripts/run.sh

Open `results/controller.vcd` in GTKWave to view the waveform.

## Validation cases
| ID | Case | Expected |
|---|---|---|
| T01 | Normal: reset=0, enable=1, a=1, b=1 | y=1 |
| T02 | `input_b` missing | Rejected (C1) |
| T03 | `input_a=2` | Rejected (C2) |

The invalid records are synthetic examples defined in `scripts/build.py`.
They are tested on the input checker, since 1-bit hardware cannot represent them.

## Assumptions and limitations
See `work/assumptions.md`.
