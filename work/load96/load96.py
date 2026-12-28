"""개발판 96 · 첫 화면: 그림 준비를 뒤에서 하면서 진행 막대를 보여 주고, 준비가 끝나면 한 번에 그린다."""
from pathlib import Path
r=Path(__file__).parent
def apply(s):
    def R(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
    s=s.replace('</style></head>','</style><style>'+(r/'load96.css').read_text()+'</style></head>',1)
    R('<svg id="road"','<div id="load96" class="load96" role="status"><b>도로를 준비하고 있어요</b><i><s></s></i></div><svg id="road"')
    R("globalThis.pearlFallback?.(e)}\n</script></body>","document.getElementById('load96')?.remove?.();globalThis.pearlFallback?.(e)}\n</script></body>")
    R("const proof84={left:post84?3:0,","const proof84={left:post84?1:0,")
    R(" return (scene,cam,w,h,small)=>{\n"," return (scene,cam,w,h,small)=>{\n  if(warm96.step===1){fit(main,w,h);r.setRenderTarget(main);if(!small)warm96.job=r.compileAsync(scene,cam);r.setRenderTarget(null);return}\n")
    R("function draw84(scene,cam){\n","const warm96={step:0,job:null,timer:0}\nfunction draw84(scene,cam){\n if(warm96.step===1){post84?.(scene,cam,r.domElement.width,r.domElement.height);return}\n")
    R("if(!tun&&city.visible)strip77(look77)","if(warm96.step!==1&&!tun&&city.visible)strip77(look77)")
    R("globalThis.refreshDrive?.()\n}catch(e)",(r/'load96.js').read_text()+"globalThis.refreshDrive?.()\n}catch(e)")
    return s
