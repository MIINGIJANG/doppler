#!/bin/sh
# 모델을 처음부터 다시 만든다. BPY=<bpy가 설치된 python> sh work/model75/make.sh [이름…]
set -eu
here=$(cd "$(dirname "$0")" && pwd);tmp=${TMPDIR:-/tmp}/doppler-model75;mkdir -p "$tmp"
names=${*:-sedan suv hatch amb fire police truck bus wheel wheel_far wheel_hd retail brick fins curtain homes terrace arcade tower cedar cedar_old busstop guide scooter cabinet railcar railpier person person_w person_s person_o tree_round tree_tall shrub lamp bench planter signal_pole signal_head jetfan}
echo "$names" | tr ' ' '\n' | xargs -P 4 -I{} "$BPY" -B "$here/one.py" "$here" {} "$tmp/{}.npz"
"$BPY" -B "$here/pack.py" "$here" "$tmp" "$here"
mkdir -p "$here/../../outputs/Road-75";mv "$here"/source/Road-75.* "$here/../../outputs/Road-75/";rmdir "$here/source"
