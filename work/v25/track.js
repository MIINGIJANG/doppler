const TRACK_NET=__MODEL__
function netPredict(x){
 const z=x.map((v,i)=>Math.max(-4,Math.min(4,(v-TRACK_NET.mean[i])/TRACK_NET.std[i])))
 const out=Array(11).fill(0)
 for(const w of TRACK_NET.weights){
  let h=z
  for(let k=0;k<6;k+=2){
   const a=w[k+1].slice()
   for(let i=0;i<h.length;i++){const r=w[k][i],v=h[i];for(let j=0;j<a.length;j++)a[j]+=v*r[j]}
   h=k<4?a.map(Math.tanh):a
  }
  for(const [lo,hi] of [[0,8],[8,11]]){
   const peak=Math.max(...h.slice(lo,hi));let sum=0
   for(let j=lo;j<hi;j++){h[j]=Math.exp(h[j]-peak);sum+=h[j]}
   for(let j=lo;j<hi;j++)out[j]+=h[j]/(sum*TRACK_NET.weights.length)
  }
 }
 return out
}
function updateTrack(A,t,row,det,d,motion){
 const state=A.trackState??={history:[],prediction:null,dir:null,move:null,held:null,votes:0,shown:null}
 const x=trackFeatures(state.history,row,t)
 if(!det){state.dir=state.move=state.held=state.shown=null;state.votes=0;return}
 if(!d)return
 const y=netPredict(x)
 const mix=.16,alpha=.54
 const prob=d.map((p,i)=>mix*p+(1-mix)*y[i])
 const q=y.slice(8);q[0]*=.78;q[1]*=.78;q[2]*=.78
 q[motion==='approach'?0:motion==='recede'||motion==='pass'?1:2]+=.22
 state.dir=state.dir?prob.map((p,i)=>alpha*p+(1-alpha)*state.dir[i]):prob
 state.move=state.move?q.map((p,i)=>.6*p+.4*state.move[i]):q
 const p=state.dir,k=p.indexOf(Math.max(...p)),sum=p.reduce((a,b)=>a+b,0)
 const next=p.slice().sort((a,b)=>b-a)[1]
 const reliable=p[k]/sum>=.56&&p[k]-next>.18
 if(reliable&&state.held===k)state.votes++
 else{state.held=reliable?k:null;state.votes=reliable?1:0}
 if(state.shown!=null&&(p[state.shown]<.41||p[k]-p[state.shown]>.12))state.shown=null
 if(state.votes>=3)state.shown=k
 const m=state.move
 state.motion=m[0]>.53?'approach':m[1]>.53?(motion==='pass'?'pass':'recede'):m[2]>.51?'steady':'unknown'
}
