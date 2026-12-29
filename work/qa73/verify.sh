#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
f=Doppler-v24-3D.html
python3 -B work/v26/build.py
cmp work/v26/v26.html "$f"
cmp "outputs/$f" "$f"
# 배포 파일은 큰 자료를 코드 뒤로 떼어 놓은 것이다. 3D 코드를 통째로 돌려 보는 검사는 떼기 전의 글로 하고,
# 둘의 내용이 같은지는 load104/test.mjs가 본다
node work/load104/test.mjs "$f" work/v26/plain.html
f=work/v26/plain.html
# 서로 상관없는 검사라 네 개씩 함께 돌린다. 하나라도 실패하면 전체가 실패한다
export f
for test in speed63/test.cjs motion64/test.cjs motion64/brake.mjs camera65/test.mjs flow69/test.cjs yield70/test.cjs yield70/exit.cjs stable71/test.cjs return74/test.mjs review59/geometry.mjs model75/test.mjs scene76/test.mjs real77/test.mjs real78/test.mjs daegu79/test.mjs street80/test.mjs cars81/test.mjs scene82/test.mjs ui83/test.mjs light84/test.mjs ui85/test.mjs scene86/test.mjs shops87/test.mjs ui88/test.mjs folk89/test.mjs dusk90/test.mjs town91/test.mjs cast92/test.mjs wet93/test.mjs replay95/test.mjs load96/test.mjs cross97/test.mjs shade98/test.mjs wet99/test.mjs fit100/test.mjs flat101/test.mjs level102/test.mjs dusk103/test.mjs sound105/test.mjs; do echo "$test"; done | xargs -P4 -I@ sh -c 'node "work/@" "$f" >"/tmp/qa.$$" 2>&1; k=$?; echo "@"; cat "/tmp/qa.$$"; rm -f "/tmp/qa.$$"; exit $k'
