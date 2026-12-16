import sys,subprocess,numpy as np
from scipy.signal import butter,sosfilt
v=sys.argv[1];sr=48000;D=15;n=sr*D;rng=np.random.default_rng(3)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
m=load({'a':'nuncaduerme.mp3','b':'demo.mp3','c':'visto.mp3'}[v])
if v=='c':
    L=int(11.4*sr);x=int(.04*sr);w=np.linspace(0,1,x)[:,None];h=m[:L].copy();h[-x:]=h[-x:]*(1-w)+m[:x]*w;m=np.vstack([h,m[x:]])
o=np.zeros((n,2));k=min(n,len(m));o[:k]=m[:k]
t=np.arange(n)/sr; g=np.ones(n)*.62; g[t<3.0]=.42; o*=g[:,None]; o[-int(.9*sr):]*=np.linspace(1,0,int(.9*sr))[:,None]
fx=np.zeros((n,2))
def put(s,at,a=.4,p=0):
    i=max(0,int(at*sr));s=s[:n-i];fx[i:i+len(s),0]+=s*a*(1-max(0,p));fx[i:i+len(s),1]+=s*a*(1+min(0,p))
def ding(f,d=.5,dec=.13): q=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f*q)+.3*np.sin(2*np.pi*2.76*f*q)*np.exp(-q/.04))*np.minimum(q/.002,1)*np.exp(-q/dec)
def pop(f): q=np.arange(int(.12*sr))/sr;return np.sin(2*np.pi*(f*q+f*.9*.03*(1-np.exp(-q/.03))))*np.exp(-q/.035)
def whoosh(d,a,b): 
    k=int(d*sr);x=rng.normal(size=k);y=sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);return y/np.abs(y).max()*np.sin(np.pi*np.arange(k)/k)**2
def thud(): q=np.arange(int(.35*sr))/sr;return np.sin(2*np.pi*(52*q+5*(1-np.exp(-q/.03))))*np.exp(-q/.1)
for j,a in enumerate([0,0.08,.4,.79,1.18,1.54]): put(ding([1047,1175,1047,1319,1175,1397][j]),a,.34,[-.3,.3][j%2])
put(whoosh(.22,500,3000),1.95,.3);put(thud(),2.1,.9);put(whoosh(.45,300,2500),2.95,.45)
put(pop(520),4.02,.5,.2);put(pop(400),6.12,.45,-.2);put(pop(520),7.02,.5,.2)
put(ding(988),8.4,.3);put(ding(1319,.7,.2),8.52,.34);put(whoosh(.35,400,2600),10.0,.4);put(pop(330),10.75,.4)
y=o+fx;y/=max(1,np.abs(y).max()/.95);y.astype(np.float32).tofile(f'raw_{v}.f32')
