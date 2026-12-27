#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
f=Doppler-v24-3D.html
python3 -B work/v26/build.py
cmp work/v26/v26.html "$f"
cmp "outputs/$f" "$f"
for test in speed63/test.cjs motion64/test.cjs motion64/brake.mjs camera65/test.mjs flow69/test.cjs yield70/test.cjs yield70/exit.cjs stable71/test.cjs return74/test.mjs review59/geometry.mjs model75/test.mjs scene76/test.mjs real77/test.mjs real78/test.mjs daegu79/test.mjs street80/test.mjs cars81/test.mjs scene82/test.mjs ui83/test.mjs light84/test.mjs ui85/test.mjs scene86/test.mjs shops87/test.mjs ui88/test.mjs folk89/test.mjs dusk90/test.mjs town91/test.mjs cast92/test.mjs wet93/test.mjs replay95/test.mjs
do
  echo "$test"
  node "work/$test" "$f"
done
