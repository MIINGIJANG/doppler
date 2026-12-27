// 걷는 사람 네 종류. 허벅지와 정강이, 어깨와 팔꿈치를 따로 돌려 실제 걸음처럼 움직인다
const cloth82=(g)=>{const m=new T.MeshLambertMaterial({color:0xffffff,vertexColors:true});m.onBeforeCompile=function(p,q){T.Material.prototype.onBeforeCompile.call(this,p,q);Object.assign(p.uniforms,{sky76,night75,walk78})
  p.vertexShader='uniform float walk78;varying vec3 body82;varying float who82;\n'+p.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
   {float fold=floor(abs(position.x)/.4+.02);transformed.x-=sign(position.x)*.4*fold;body82=vec3(transformed.xy,fold);who82=fract(instanceMatrix[3].x*7.31);
    // 팔에 딸려 가는 정도는 x에 0.4m씩 더해 실려 온다(work/model75/folk.py)
    float s=sign(position.x),still=step(.122,instanceMatrix[3].y),ph=mix(walk78*5.6+who82*40.,.9,still),k=mix(1.,.10,still),arm=fold/3.,leg=${g==='wall'?'0.':'(1.-smoothstep(.76,.92,position.y))*step(fold,.5)'};
    float c=cos(ph)*s,sn=sin(ph)*s;vec2 v=transformed.zy;
    float kn=(.12+.90*max(0.,c)*max(0.,c))*k*(1.-smoothstep(.42,.54,v.y))*leg;v-=vec2(-.02,.48);v=vec2(v.x*cos(kn)-v.y*sin(kn),v.y*cos(kn)+v.x*sin(kn));v+=vec2(-.02,.48);
    float th=(sn*.42+.06)*k*leg;v.y-=.90;v=vec2(v.x*cos(th)+v.y*sin(th),v.y*cos(th)-v.x*sin(th));v.y+=.90;
    float el=(.40-.18*sn)*mix(.6,1.,k)*(1.-smoothstep(1.03,1.16,v.y))*arm;v.y-=1.10;v=vec2(v.x*cos(el)+v.y*sin(el),v.y*cos(el)-v.x*sin(el));v.y+=1.10;
    float sh=(-sn*.38-.04)*k*arm;v.y-=1.35;v=vec2(v.x*cos(sh)+v.y*sin(sh),v.y*cos(sh)-v.x*sin(sh));v.y+=1.35;
    ${g==='wall'?'v.x+=sin(ph)*clamp(transformed.x*9.,-1.,1.)*.05*k*(1.-smoothstep(.60,.95,position.y))*step(fold,.5);v.x+=sign(v.x)*(.02+.10*abs(sn))*k*(1.-smoothstep(.56,.88,position.y))*step(fold,.5);':''}
    v.x-=max(0.,position.y-.9)*.045*k;v.y+=(abs(cos(ph))-1.)*.030*k;transformed.zy=v;}`)
  p.fragmentShader='varying vec3 body82;varying float who82;uniform vec3 sky76;uniform float night75;\n'+p.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   {${g==='wall'?`diffuseColor.rgb*=.86+.13*sin(body82.y*31.+body82.x*17.+who82*9.)*sin(body82.x*23.+body82.y*9.);`
   :`float low=step(.10,body82.y)*step(body82.y,.86)*step(body82.z,.5);vec3 dye=who82<.3?vec3(.75,.9,1.35):who82<.55?vec3(2.6,2.1,1.5):who82<.8?vec3(.8):vec3(1.7,1.75,1.8);diffuseColor.rgb*=mix(vec3(1.),dye,low);diffuseColor.rgb*=1.-low*.20*(.5+.5*sin(body82.y*46.+sin(body82.x*40.)*2.));`}}`)
   .replace('#include <lights_fragment_maps>','#include <lights_fragment_maps>\nirradiance+=sky76*(.75+.45*inverseTransformDirection(normal,viewMatrix).y)+vec3(1.,.72,.44)*night75*1.1;')}
 m.customProgramCacheKey=()=>'cloth82'+g;return m}
const wear82={wall:cloth82('wall'),trim:cloth82('trim')}
const crowd82=['person','person_w','person_s','person_o'].map(name=>['near','far'].map(lod=>Object.entries(kit75(name)[lod]).map(([g,geo])=>{const m=new T.InstancedMesh(geo,wear82[g],people78.length);m.frustumCulled=false;m.castShadow=false;m.visible=false;m.userData.crowd=name;if(g==='wall')m.setColorAt(0,new T.Color());folk78.add(m);return m})))
people78.forEach((q,i)=>{q.kind=[0,1,3,1,2,0,1][i%7]})
// 정류장에서 버스를 기다리는 사람들. 거리와 함께 움직인다
for(const [s,j] of [[1,10],[-1,26]])for(const [k,u,w] of [[1,.55,-1.9],[2,.9,.9],[3,.35,2.3],[0,1.15,-.7]])people78.push({x:-5.25+s*(11+u),at:315-j*8+w,v:0,k:.94+.03*k,kind:k,face:s,c:people78[k*5+j].c})
const look82=new T.Quaternion(),up82=new T.Vector3(0,1,0),fill82=crowd82.map(()=>[0,0])
const blot78=new T.InstancedMesh(new T.PlaneGeometry(.95,.95).rotateX(-Math.PI/2),sm,people78.length);blot78.frustumCulled=false;folk78.add(blot78)
function folkUpdate(mx,now,gap,half){
 walk78.value=now;let n=0;const base=mx%352;for(const f of fill82)f[0]=f[1]=0
 for(const q of people78){const w=((q.at+q.v*now+mx)%352+352)%352-315;if(w>-10||w<-170||w>cityCut78.z||Math.abs(w-gap)<half||!q.v&&!(mood79.v&5))continue
  const y=q.v?.12:.124,turn=q.v?(q.v<0?turn78:flip78):look82.setFromAxisAngle(up82,q.face*1.57+(q.k-.98)*9),lod=w<-46?1:0,f=fill82[q.kind],at=f[lod]++
  streetMatrix.compose(spot78.set(q.x,y,w-base),turn,size78.set(q.k*(.94+.12*((q.x*3.7)%1+1)%1),q.k,q.k));for(const m of crowd82[q.kind][lod]){m.setMatrixAt(at,streetMatrix);if(m.instanceColor)m.setColorAt(at,q.c)}
  spot78.y=.135;streetMatrix.compose(spot78,turn78,size78);blot78.setMatrixAt(n++,streetMatrix)}
 blot78.count=n;blot78.instanceMatrix.needsUpdate=true
 for(const [k,lods] of crowd82.entries())for(const [l,set] of lods.entries())for(const m of set){m.count=fill82[k][l];m.visible=m.count>0;if(m.visible){m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}}
}
