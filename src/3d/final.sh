#!/bin/bash
cd /home/user/noach3d; for s in p4 p1 cover p2 p5 p6 p7 p3 pA pB; do s0=$SECONDS; nice -n 5 venv/bin/python scenes.py $s out/$s.png > out/$s.log 2>&1 && echo "$s $((SECONDS-s0))s" || { echo "FAIL $s"; grep -v render out/$s.log | tail -5; }; done
