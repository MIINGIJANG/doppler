import numpy as np,sys,os,json,glob
def energy(x,n,step):
 p=np.lib.stride_tricks.sliding_window_view(x,n,axis=1)[:,::step,:]
 pow=np.sum(abs(np.fft.rfft(p*np.hanning(n),axis=-1))**2,axis=0)
 # common spectral weight per band from nearby bins, central three vs neighbourhood
 end=round(n*1900/22050)
 pp=np.pad(pow,((0,0),(1,0))).cumsum(1)
 j=np.arange(round(530*n/22050),end)
 w=round(260*n/22050)
 core=pp[:,j+2]-pp[:,j-1]
 ref=pp[:,j+w+1]-pp[:,j-w]-core
 e=10*np.log10((core+1e-12)/(ref+1e-12)*(2*w-2)/3)
 return np.clip(e-2,-2,10)
def match(e,slopes,length):
 idx=np.arange(e.shape[1])
 window=np.lib.stride_tricks.sliding_window_view(e,length,axis=0)
 rows=np.arange(len(window))[:,None]
 out=[]
 for slope in slopes:
  z=0
  for j in range(length):
   i=idx+int(round(j*slope))
   z=z+np.where((i>=0)&(i<len(idx)),window[:,i.clip(0,len(idx)-1),j],-2)
  out.append(z.max(1)/length)
 return np.max(out,axis=0)
def top(x,k):
 return round(np.max(np.convolve(x,np.ones(k)/k,'valid')),2)
for f in sorted(glob.glob('work/v26/data/*.bin')):
 i=int(f[-8:-4])
 if i>=4896:continue
 d=json.load(open(f[:-4]+'.json'));o=d['opts'];kind=d['kind']
 if kind not in sys.argv[1:]:continue
 x=np.fromfile(f,np.float32).reshape(2,-1)
 e=energy(x,2048,1024);es=energy(x,512,512)
 a=match(e,[-2.2,-1.7,-1.3,1.3,1.7,2.2],8)
 b=match(es,[-3.5,-2.8,-2.2,2.2,2.8,3.5],5)
 c=match(e,[0],7)
 print(i,kind,o['siren'],o['win'],*[float(v) for v in (top(a,1),top(a,9),top(b,1),top(b,20),top(c,1),top(c,14))],flush=True)
