import numpy as np,os,sys,json
root='work/v25/'
data=np.fromfile(root+'train.bin',np.float32).reshape(-1,87)
val=np.fromfile(root+'val.bin',np.float32).reshape(-1,87)
x=data[:,14:]
mean=x.mean(0);std=np.maximum(x.std(0),.024)
norm=lambda z:np.clip((z[:,14:]-mean)/std,-4,4)
def targets(d):
 sectors=np.rint(d[:,2]/(np.pi/4)).astype(int)%8
 motion=np.where(np.abs(d[:,3])<2,2,(d[:,3]>0).astype(int))
 return sectors,motion
def labels(d):
 s,m=targets(d);y=np.zeros((len(d),11),np.float32)
 q=np.arange(len(d));y[q,s]=.94;y[q,(s+1)%8]=.03;y[q,(s-1)%8]=.03;y[q,8+m]=1
 return y
def soft(y):
 v=np.exp(y-y.max(1,keepdims=True));return v/v.sum(1,keepdims=True)
def forward(x,w):
 h=np.tanh(x@w[0]+w[1]);g=np.tanh(h@w[2]+w[3]);v=g@w[4]+w[5]
 return h,g,np.concatenate([soft(v[:,:8]),soft(v[:,8:])],axis=1)
def metrics(d,p):
 s,m=targets(d);f=np.cos(d[:,2]);l=np.sin(d[:,2])
 def axis(mask,a,b):
  diff=p[:,a].sum(1)-p[:,b].sum(1);ix=np.abs(mask)>.5
  return np.mean(np.where(np.abs(diff[ix])<.02,.5,(mask[ix]*diff[ix]>0)))
 mm=p[:,8:].argmax(1);q=(m!=2)&(mm!=2)
 return np.round([np.mean(p[:,:8].argmax(1)==s),axis(f,[7,0,1],[3,4,5]),axis(l,[1,2,3],[5,6,7]),np.mean(m[q]==mm[q]),q.sum()/sum(m!=2)],4)
def original(d):return np.c_[d[:,6:14],np.eye(3)[d[:,5].astype(int)]]
def train(seed,epochs):
 rng=np.random.default_rng(seed);X=norm(data);Y=labels(data)
 w=[]
 for a,b in [(X.shape[1],44),(44,26),(26,11)]:
  w+=[(rng.normal(size=(a,b))/np.sqrt(a)).astype(np.float32),np.zeros(b,np.float32)]
 v=[np.zeros_like(u) for u in w];r=[np.zeros_like(u) for u in w]
 i=0
 for ep in range(epochs):
  idx=rng.permutation(len(X))
  for j in range(0,len(idx),256):
   ii=idx[j:j+256];x=X[ii];y=Y[ii];i+=1
   h,g,p=forward(x,w)
   dp=(p-y)/len(ii);dp[:,8:]*=.77
   dg=(dp@w[4].T)*(1-g*g);dh=(dg@w[2].T)*(1-h*h)
   grads=[x.T@dh,dh.sum(0),h.T@dg,dg.sum(0),g.T@dp,dp.sum(0)]
   lr=.0026*(1-.76*ep/epochs)*(1-.999**i)**.5/(1-.9**i)
   for k,a in enumerate(grads):
    a+=.00052*w[k];v[k]=.9*v[k]+.1*a;r[k]=.999*r[k]+.001*a*a;w[k]-=lr*v[k]/(np.sqrt(r[k])+1e-7)
  if ep in [1,4,9,14,19,29,epochs-1] and len(val):
   p=forward(norm(val),w)[2];print('epoch',ep+1,metrics(val,p),flush=True)
 return w
print('train cases',len(np.unique(data[:,0])),'frames',len(x),'validation cases',len(np.unique(val[:,0])))
if len(val):print('val baseline',metrics(val,original(val)))
weights=[train(934+71*i,int(sys.argv[1])) for i in range(int(sys.argv[2]))]
if len(val):
 p=np.mean([forward(norm(val),w)[2] for w in weights],axis=0)
 print('val ensemble',metrics(val,p))
 for z in [0,.1,.2,.3,.4,.5,.6]:
  print(z,metrics(val,p*(1-z)+z*original(val)))
dump=lambda v:np.round(v.astype(float),5).tolist()
json.dump({'mean':dump(mean),'std':dump(std),'weights':[[dump(a) for a in w] for w in weights]},open(root+sys.argv[3]+'.json','w'),separators=(',',':'))
