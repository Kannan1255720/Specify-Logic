#!/usr/bin/env bash
# Reproduces everything. Needs Python 3 and Icarus Verilog.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/build.py
iverilog -g2012 -o sim rtl/controller.v tb/tb_controller.v
vvp sim | tee results/sim_log.txt
grep -q ", 0 FAIL" results/sim_log.txt

# Fault check: each deliberately wrong design must make the testbench fail
: > results/fault_check.txt
mutate() {
  sed "$2" rtl/controller.v > mutant.v
  iverilog -g2012 -o sim mutant.v tb/tb_controller.v
  out=$(vvp sim)
  if echo "$out" | grep -q ", 0 FAIL"; then verdict="NOT CAUGHT"; else verdict="CAUGHT"; fi
  echo "$1: $verdict" | tee -a results/fault_check.txt
}
mutate "async reset"     's/posedge clk)/posedge clk or posedge reset)/'
mutate "hold on disable" '/else$/,/;/d'
mutate "OR instead of AND" 's/input_a & input_b;/input_a | input_b;/'
vvp_out=$(iverilog -g2012 -o sim rtl/controller.v tb/tb_controller.v && vvp sim)  # restore good VCD
rm -f sim mutant.v
! grep -q "NOT CAUGHT" results/fault_check.txt
