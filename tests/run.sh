#!/bin/sh
# Runs the main checks. First time: npm install && pip install playwright && playwright install chromium
cd "$(dirname "$0")" || exit 1
(cd .. && exec python3 -m http.server 8765 >/dev/null 2>&1) & SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT
sleep 1
bad=0
t(){ echo "== $*"; out=$("$@" 2>&1); r=$?; echo "$out" | tail -12; if [ $r -ne 0 ] || echo "$out" | grep -Eq "FAIL|Traceback"; then bad=1; echo "-> CHECK THIS ONE"; fi; }
t node games.js
t python3 wiz.py
t python3 suit_leak.py
t python3 arc_t.py
t python3 arc2.py
t python3 eat_t.py
t python3 tap_t.py
if [ "$1" = all ]; then t python3 furn_t.py; t python3 furn2.py; t python3 fw_t.py; t python3 lkp.py; t python3 lkn.py; t python3 diag_t.py; for m in modern apollo shuttle; do t python3 rk4.py $m; done; t python3 rk2.py; fi
[ $bad = 0 ] && echo "ALL GOOD" || echo "SOMETHING NEEDS A LOOK"
exit $bad
