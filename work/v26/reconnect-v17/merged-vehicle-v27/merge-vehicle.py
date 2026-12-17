from pathlib import Path
import hashlib,sys,re
source,out=map(Path,sys.argv[1:])
base=source.read_bytes()
H=lambda x:hashlib.sha256(x).hexdigest()
assert H(base)=="7f37eb4510817283f9e36f7ae8fc71990dc2eda2ccb897e27a0124ecca62037e"
s=base.decode()
start=s.index('<section class="sec" aria-labelledby="setH">')
end=s.index('</section>',start)
chunk=s[start:end]
a='  <div class="cols">\n  <div class="card">\n    <h3><span class="ico">'
b='''  <div class="cols">
  <div class="card vehicleSetup" role="group" aria-labelledby="vehicleSettingsTitle">
    <h3 id="vehicleSettingsTitle">차량 설정</h3>
    <div class="vehicleBody">
      <div class="vehicleGroup vehicleOuter" role="group" aria-labelledby="vehicleOuterTitle">
    <h4 id="vehicleOuterTitle"><span class="ico">'''
c='''차량 외부</h3>'''
d='''차량 외부</h4>'''
e='''  </div>
  <div class="card">
    <h3><span class="ico">'''
f='''      </div>
      <div class="vehicleGroup vehicleInner" role="group" aria-labelledby="vehicleInnerTitle">
    <h4 id="vehicleInnerTitle"><span class="ico">'''
g='''차량 내부</h3>'''
h='''차량 내부</h4>'''
j='''  </div>
  </div>
'''
k='''      </div>
    </div>
  </div>
  </div>
'''
for x,y in [(a,b),(c,d),(e,f),(g,h)]:
 assert chunk.count(x)==1,x
 chunk=chunk.replace(x,y,1)
assert chunk.endswith(j)
chunk=chunk[:-len(j)]+k
s=s[:start]+chunk+s[end:]
old='.dashboardWrap section[aria-labelledby=setH] .cols>.card:first-child'
new='.dashboardWrap section[aria-labelledby=setH] .vehicleOuter'
assert s.count(old)==15,s.count(old)
s=s.replace(old,new)
s=s.replace(new+'>h3{grid-column:1/-1}',new+'>h4{grid-column:1/-1}',1)
s=s.replace(new+' h3{margin-bottom:0}',new+' h4{margin-bottom:0}',1)
old='.dashboardWrap section[aria-labelledby=setH] .cols>.card:nth-child(2)'
assert s.count(old)==2
s=s.replace(old,'.dashboardWrap section[aria-labelledby=setH] .vehicleInner')
a='  .dashboardWrap section[aria-labelledby=setH] .cols{grid-template-columns:minmax(0,2.15fr) minmax(0,1fr)}\n'
assert s.count(a)==1
s=s.replace(a,'',1)
css='''
/* Single vehicle settings card, with both existing groups retained. */
.dashboardWrap section[aria-labelledby=setH] .cols{grid-template-columns:minmax(0,1fr)}
.dashboardWrap>.sec .vehicleSetup>h3{font-size:18px;line-height:1.3;margin:0 0 14px}
.vehicleSetup .vehicleBody{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;align-items:start}
.vehicleSetup .vehicleGroup{min-inline-size:0;container-type:inline-size}
.vehicleSetup .vehicleGroup>h4{display:flex;align-items:center;gap:7px;min-width:0;margin:0 0 10px;font-size:15px;line-height:1.3}
.vehicleSetup .vehicleGroup>h4 .ico{display:grid;place-items:center;width:28px;height:28px}
.vehicleSetup .vehicleInner{padding-block-start:14px;border-block-start:1px solid #e2e9f0}
.vehicleSetup .vehicleInner .seg button{min-block-size:44px}
.vehicleSetup .vehicleInner .seg button:focus-visible{outline:2px solid #174f9a;outline-offset:1px;position:relative;z-index:1}
@media (min-width:1060px){
 .vehicleSetup .vehicleBody{grid-template-columns:minmax(0,1fr) minmax(215px,24%)}
 .vehicleSetup .vehicleInner{padding-block-start:0;padding-inline-start:16px;border-block-start:0;border-inline-start:1px solid #e2e9f0}
}
'''
style='</style><script>new MutationObserver'
assert s.count(style)==1
s=s.replace(style,css+style,1)
result=s.encode()
scripts=lambda x:re.findall(rb'<script\b[^>]*>[\s\S]*?</script>',x)
assert scripts(result)==scripts(base)
for control in [b'data-s="',b'data-p="',b'data-vt="',b'data-env="',b'data-wall="',b'data-o="',b'data-lv="']:
 assert re.findall(control+rb'[^"]+"',result)==re.findall(control+rb'[^"]+"',base)
assert not out.exists() or out.read_bytes()==result
out.write_bytes(result)
print(H(result),len(result)-len(base))
