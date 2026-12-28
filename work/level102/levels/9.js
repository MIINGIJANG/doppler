// LEVEL 9 · 색감과 마무리
// 가장자리의 계단을 매끈하게 하고 결을 또렷하게 세운 뒤, 넓은 범위의 명암을 살리고 시간대마다 영화 같은 색을 입힌다. 색 변환 직전에 한 번만 한다.
{
 const eye=level102.tool.eye,small=level102.tool.sheet(8),soft=[level102.tool.sheet(8),level102.tool.sheet(8)]
 const a={map:{value:null}},b={map:{value:null},side:{value:new T.Vector2()}},g={...eye,map:{value:null},base:{value:null},curve:{value:new T.Vector4()},low:{value:new T.Vector3()},high:{value:new T.Vector3()},fine:{value:new T.Vector4()}}
 const LUM='float lum(vec3 c){return dot(c,vec3(.2126,.7152,.0722));}'
 const shrink=level102.tool.pass(`uniform sampler2D map;${LUM}void main(){vec2 e=1./vec2(textureSize(map,0));float s=0.;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=log(.004+min(lum(texture2D(map,at+(vec2(x,y)-1.5)*2.*e).rgb),20.));gl_FragColor=vec4(s/16.);}`,a)
 const blur=level102.tool.pass(`uniform sampler2D map;uniform vec2 side;void main(){float c=texture2D(map,at).r,s=0.,w=0.;for(int i=-8;i<=8;i++){float v=texture2D(map,at+side*float(i)).r,k=exp(-float(i*i)*.03)*exp(-abs(v-c)*.55);w+=k;s+=k*v;}gl_FragColor=vec4(s/w);}`,b)
 const finish=level102.tool.pass(level102.tool.EYE+LUM+`uniform sampler2D map,base;uniform vec4 curve,fine;uniform vec3 low,high;
  vec3 px(vec2 o){return texture2D(map,at+o/size).rgb;}
  // 눈에 보이는 밝기로 바꿔 견준다. 아주 밝은 등불 하나에 가장자리가 끌려가지 않는다
  float see(vec3 c){float l=lum(c);return sqrt(l/(l+.6));}
  void main(){
   vec3 c=px(vec2(0.)),n=px(vec2(0.,1.)),s=px(vec2(0.,-1.)),e=px(vec2(1.,0.)),w=px(vec2(-1.,0.));
   float m=see(c),ln=see(n),ls=see(s),le=see(e),lw=see(w),top=max(m,max(max(ln,ls),max(le,lw))),bot=min(m,min(min(ln,ls),min(le,lw))),span=top-bot;
   vec3 o=c;
   if(span>max(.045,top*.10)){
    float nw=see(px(vec2(-1.,1.))),ne=see(px(vec2(1.,1.))),sw=see(px(vec2(-1.,-1.))),se=see(px(vec2(1.,-1.)));
    vec2 d=vec2(-((nw+ne)-(sw+se)),((nw+sw)-(ne+se)));float k=max((nw+ne+sw+se)*.03,.008),r=1./(min(abs(d.x),abs(d.y))+k);d=clamp(d*r,-6.,6.);
    vec3 A=.5*(px(d*(-1./6.))+px(d*(1./6.))),B=A*.5+.25*(px(-d*.5)+px(d*.5));float l=see(B);o=l<min(bot,min(min(nw,ne),min(sw,se)))||l>max(top,max(max(nw,ne),max(sw,se)))?A:B;o=mix(c,o,.80);
   }else{ // 결 세우기: 가장자리가 아닌 곳에서만, 이웃의 밝기를 넘지 않게
    vec3 q=c+(c*4.-n-s-e-w)*fine.x;o=clamp(q,min(c,min(min(n,s),min(e,w)))*.94,max(c,max(max(n,s),max(e,w)))*1.06);}
   float l=max(lum(o),1e-4),b=exp(texture2D(base,at).r)-.004;
   // 넓은 명암: 둘레보다 어두운 곳은 조금 더 어둡게, 밝은 곳은 조금 더 밝게
   float q=clamp(l/max(b,1e-3),.25,4.);o*=pow(q,fine.y);l=max(lum(o),1e-4);
   // 가운데 밝기(.18)를 축으로 한 대비, 그리고 그늘과 밝은 곳의 색
   float t=pow(l*curve.x/.18,curve.y)*.18,shade=1.-smoothstep(.0,.30,t),lift=smoothstep(.22,1.5,t);o*=t/l;
   o=mix(vec3(t),o,curve.z*mix(1.,.90,lift));o=max(o,0.);o*=mix(vec3(1.),low,shade);o*=mix(vec3(1.),high,lift);
   float p=grain(floor(gl_FragCoord.xy)+vec2(5.588*mod(tick102,64.)))+grain(floor(gl_FragCoord.yx)+vec2(47.+3.2*mod(tick102,59.)))-1.;o*=1.+p*fine.z*(1.-.6*lift);
   gl_FragColor=vec4(o,1.);}`,g)
 level102.add(9,{
  frame(t,at){const tun=street76.tun.value>.5
   if(tun){g.curve.value.set(1.28,1.14,1.08,0);g.low.value.set(.96,.99,1.04);g.high.value.set(1.03,1.0,.96);g.fine.value.set(.16,.14,.030,0)}
   else if(at.rain){g.curve.value.set(1.10,1.15,1.10,0);g.low.value.set(.93,.98,1.10);g.high.value.set(1.04,1.0,.97);g.fine.value.set(.17,.18,.028,0)}
   else{g.curve.value.set(1.0,1.12,1.06,0);g.low.value.set(.93,.98,1.09);g.high.value.set(1.05,1.0,.93);g.fine.value.set(.17,.20,.024,0)}},
  hdr(t,o){
   if(pace77.level>=3)return false
   for(const s of [small,...soft])s.fit(o.width,o.height);a.map.value=o.input;shrink(small)
   b.map.value=small.texture;b.side.value.set(1/small.width,0);blur(soft[0]);b.map.value=soft[0].texture;b.side.value.set(0,1/small.height);blur(soft[1])
   g.map.value=o.input;g.base.value=soft[1].texture;finish(o.output)
  }
 })
}
