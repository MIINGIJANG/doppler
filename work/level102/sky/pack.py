"""python3 work/level102/sky/pack.py <bake.mjs가 png를 둔 폴더>   굽힌 하늘을 webp로 줄여 이 폴더에 넣는다. Pillow가 필요하다"""
import sys
from pathlib import Path
from PIL import Image
here=Path(__file__).resolve().parent
for p in sorted(Path(sys.argv[1]).glob('*-*.png')):
    out=here/(p.stem.replace('-','_')+'.webp');Image.open(p).convert('RGB').save(out,quality=93,method=6);print(out.name,out.stat().st_size//1024,'KB')
