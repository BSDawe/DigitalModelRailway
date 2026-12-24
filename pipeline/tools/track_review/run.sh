#!/bin/bash
# the review of the whole map's track (24 December 2026): scan, then runs out and back, corners, junctions. From pipeline/: bash tools/track_review/run.sh  (about 4 minutes; results in tools/out/)
# junc.py also needs tools/out/raw.npz (every trace file at 25 m: tools/track_review/raw.py)
python3 tools/track_scan.py > tools/out/track_scan.txt
for s in spur spur2 spur3 corner junc; do python3 tools/track_review/$s.py > tools/out/$s.txt 2>&1 || echo "$s failed"; done; echo REVIEWED
python3 tools/track_review/lines.py > tools/out/lines.txt
