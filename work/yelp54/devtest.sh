for i in 0 1 2 3; do node devscore.cjs $i >v$i.log 2>&1 & done
wait
python3 summary.py
