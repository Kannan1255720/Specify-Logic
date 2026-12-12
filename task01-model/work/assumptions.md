# Assumptions and constraints (Task 01, synthetic data)

## Inputs
- A1: The files in `input/` are never edited. Outputs go to `work/` and `results/`.
- A2: `case_id` is text. The other fields are single bits with no physical unit.
- C1: Every field is present and non-empty. Violations are rejected, never filled in.
- C2: `reset`, `enable`, `input_a`, `input_b`, `expected_output` are exactly 0 or 1.

## Clock and reset
- K1: One clock, `clk`; the rising edge is active.
- K2: `y` is registered and updates one rising edge after inputs are applied.
- K3: Inputs change on the falling edge, so they are stable at the rising edge.
- K4: `reset` is active-high and synchronous. This is a design choice: the data cannot show it.
- K5: `reset` has the highest priority.
- K6: `enable` is active-high. When low, `y` is cleared, not held. Each data row is read as
  independent of the previous output.
- K7: `y` is undefined at power-up until reset is sampled once.

## Limitations
- Behavioural RTL simulation only: no synthesis, timing or gate-level checks.
- The 16 rows cover every input combination, but not every sequence of inputs.
- Illegal values are rejected by the Python checker. Hardware cannot detect them.
