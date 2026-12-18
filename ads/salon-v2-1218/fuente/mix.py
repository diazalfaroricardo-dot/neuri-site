# Sonido: pista CC0 «Cute Happy Background Music» (Seth_Makes_Sounds, freesound 666720) + efectos sintéticos
import subprocess,numpy as np
from scipy.signal import butter,sosfilt
sr=48000;D=15;n=sr*D;rng=np.random.default_rng(3)
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','demo.mp3','-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
o=np.zeros((n,2));k=min(n,len(m));o[:k]=m[:k]*.5;o[-int(.9*sr):]*=np.linspace(1,0,int(.9*sr))[:,None];fx=np.zeros((n,2))
def put(s,at,a=.4,p=0):
    i=max(0,int(at*sr));s=s[:n-i];fx[i:i+len(s),0]+=s*a*(1-max(0,p));fx[i:i+len(s),1]+=s*a*(1+min(0,p))
def ding(f,d=.5,dec=.13): q=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f*q)+.3*np.sin(2*np.pi*2.76*f*q)*np.exp(-q/.04))*np.minimum(q/.002,1)*np.exp(-q/dec)
def pop(f): q=np.arange(int(.12*sr))/sr;return np.sin(2*np.pi*(f*q+f*.027*(1-np.exp(-q/.03))))*np.exp(-q/.035)
def nz(d,a,b): k=int(d*sr);y=sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),rng.normal(size=k));return y/np.abs(y).max()*np.sin(np.pi*np.arange(k)/k)**2
def buzz(): q=np.arange(int(.42*sr))/sr;return np.sign(np.sin(2*np.pi*150*q))*.35*np.exp(-q/.25)+np.sin(2*np.pi*75*q)*np.exp(-q/.2)
for a in (0,4.35,8.25): put(buzz(),a,.22)
put(ding(1047),0,.26,-.2);put(ding(1175),.06,.24,.2)
for a in (1.2,5.1,9.15): put(pop(520),a,.5,.2)
put(pop(400),4.35,.4,-.2);put(pop(400),8.25,.4,-.2)
put(ding(988),6.02,.3);put(ding(1319,.7,.2),6.14,.34)
for i in range(5):
    for j in range(3):
        t=-.22+i*2.06+j*.56
        if t>=0: put(nz(.42,1800,5200),t,.06,(i-2)*.2)   # pasada del pincel
put(nz(.6,300,2500),7.65,.35);put(nz(.45,250,1800),10.95,.3);put(pop(110),11.43,.8);put(pop(330),11.5,.35)
y=o+fx;y/=max(1,np.abs(y).max()/.93);y.astype(np.float32).tofile('raw.f32')
subprocess.run('ffmpeg -v error -y -f concat -i lista.txt -f f32le -ar 48000 -ac 2 -i raw.f32 -map 0:v -map 1:a -c:v copy -af loudnorm=I=-16:TP=-2.5 -ar 48000 -c:a aac -b:a 160k -movflags +faststart neuri-bots-salon-v2-9x16.mp4',shell=True,check=True)
