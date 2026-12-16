import sys,subprocess,numpy as np
from scipy.signal import butter,sosfilt
v=sys.argv[1];sr=48000;D=13.5;n=int(sr*D);rng=np.random.default_rng(3)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
m=load('visto.mp3')
if True:
    L=int(11.4*sr);x=int(.04*sr);w=np.linspace(0,1,x)[:,None];h=m[:L].copy();h[-x:]=h[-x:]*(1-w)+m[:x]*w;m=np.vstack([h,m[x:]])
o=np.zeros((n,2));k=min(n,len(m));o[:k]=m[:k]
t=np.arange(n)/sr; g=np.ones(n)*.62; g[t<9.2]=.5; o*=g[:,None]; o[-int(.9*sr):]*=np.linspace(1,0,int(.9*sr))[:,None]
fx=np.zeros((n,2))
def put(s,at,a=.4,p=0):
    i=max(0,int(at*sr));s=s[:n-i];fx[i:i+len(s),0]+=s*a*(1-max(0,p));fx[i:i+len(s),1]+=s*a*(1+min(0,p))
def ding(f,d=.5,dec=.13): q=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f*q)+.3*np.sin(2*np.pi*2.76*f*q)*np.exp(-q/.04))*np.minimum(q/.002,1)*np.exp(-q/dec)
def pop(f): q=np.arange(int(.12*sr))/sr;return np.sin(2*np.pi*(f*q+f*.9*.03*(1-np.exp(-q/.03))))*np.exp(-q/.035)
def whoosh(d,a,b): 
    k=int(d*sr);x=rng.normal(size=k);y=sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);return y/np.abs(y).max()*np.sin(np.pi*np.arange(k)/k)**2
def thud(): q=np.arange(int(.35*sr))/sr;return np.sin(2*np.pi*(52*q+5*(1-np.exp(-q/.03))))*np.exp(-q/.1)
for j,a in enumerate([0,.95,1.9,3.1,4.9,6.0,7.5]):
    if j%2: put(pop(560),a,.6,.2)
    else: put(pop(300),a,.7,-.2);put(ding(1047,.3,.08),a,.12)
put(whoosh(.45,300,2500),9.1,.5);put(thud(),9.5,.8);put(ding(1319,.7,.2),10.1,.3)
y=o+fx;y/=max(1,np.abs(y).max()/.95);y.astype(np.float32).tofile(f'raw_{v}.f32')
