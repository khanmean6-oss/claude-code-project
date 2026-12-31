#!/bin/bash
# Render every picture at full size into out/. Skips files that already exist, so it can be stopped and run again.
# BPY=/path/to/python (one that has bpy). About 4 hours on 4 CPU cores.
cd "$(dirname "$0")"; mkdir -p out; PY=${BPY:-python}
go(){ "$PY" "$@" 2>&1 | grep -iE "error|Traceback|line |Saved"; }
one(){ [ -s "out/$2.png" ] || go "$1.py" "$2" "$3" "$4" "$5" "out/$2.png"; }
turn(){ local m=(); for k in $(seq 0 "$3"); do [ -s "out/$4$(printf %02d "$k").png" ] || m+=("$k"); done
  [ ${#m[@]} -eq 0 ] || go "$1.py" "$2" 1600 1600 12 "out/$4%02d.png" "$(IFS=,; echo "${m[*]}")"; }
one sc front 2400 2658 32
for v in cut sto liv bd1 kit bd2 bth; do one sci $v 2560 1920 36; done
for v in jas hyd roof rveg; do one sc $v 2560 1920 32; done
one sc4 hid 2560 1920 36; one sc4 wc 2560 1920 36
for v in pl pk pa pb; do one sc4 $v 5120 2560 20; done
turn sc spin 35 s
for v in cg cf ct; do turn sc4 $v 36 $v; done
