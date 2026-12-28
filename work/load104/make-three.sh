#!/bin/sh
# three.js 원본(work/three.*.js)을 공백과 이름만 줄여 three.deflate로 만든다. 빼는 기능은 없다. esbuild가 필요하다.
#   ESBUILD=<esbuild 실행 파일> sh work/load104/make-three.sh
set -eu
cd "$(dirname "$0")"
t=$(mktemp -d);cp ../three.core.js ../three.module.js "$t"
"${ESBUILD:-esbuild}" "$t/three.module.js" --bundle --minify --format=esm --legal-comments=inline --outfile="$t/three.min.js"
python3 - "$t" <<'P'
import sys,zlib,json,hashlib,pathlib
t=pathlib.Path(sys.argv[1]);b=(t/'three.min.js').read_bytes();c=zlib.compressobj(9,zlib.DEFLATED,-15);d=c.compress(b)+c.flush()
pathlib.Path('three.deflate').write_bytes(d)
pathlib.Path('three.json').write_text(json.dumps({'size':len(b),'from':[hashlib.sha256((t/n).read_bytes()).hexdigest() for n in ('three.core.js','three.module.js')]})+'\n')
print(len(b),len(d))
P
rm -r "$t"
