import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;rng=np.random.default_rng(7)
def env(n,a,d):
  t=np.arange(n)/sr;e=np.minimum(1,t/max(a,1e-4))*np.exp(-np.maximum(0,t-a)/d);return e
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,'low',fs=sr,output='sos'),x)
def whoosh(dur=.45):
  n=int(dur*sr);x=rng.standard_normal(n);out=np.zeros(n);seg=512
  for i in range(0,n,seg):
    k=i/n;f=300+2500*np.sin(np.pi*k)**2;out[i:i+seg]=bp(x[i:i+seg]*1.0,max(100,f*.6),f*1.4)[:len(out[i:i+seg])]
  e=np.sin(np.pi*np.linspace(0,1,n))**2;return lp(out*e,6000)*1.2
def tone(f0,f1,dur,dec,harm=(1,)):
  n=int(dur*sr);t=np.arange(n)/sr;f=np.linspace(f0,f1,n);ph=2*np.pi*np.cumsum(f)/sr
  y=sum(np.sin(ph*h)/(i+1) for i,h in enumerate(harm));return y*env(n,.003,dec)
SND={
 'whoosh':whoosh(.42),
 'pop':tone(900,520,.12,.04),
 'check':np.r_[tone(1200,1200,.08,.03),tone(1650,1650,.18,.06)],
 'tick':tone(2400,2400,.03,.006),
 'ding':tone(1320,1320,.9,.35,(1,2.01,3.02)),
 'chime':np.r_[tone(880,880,.25,.2,(1,2,3)),tone(1320,1320,1.2,.5,(1,2,3))],
 'impact':tone(110,45,.7,.22)+lp(rng.standard_normal(int(.7*sr)),900)*env(int(.7*sr),.002,.06)*.6,
 'stinger':tone(220,440,.5,.18,(1,1.5,2))*.7+whoosh(.5)*.4,
 'glitch':np.concatenate([bp(rng.standard_normal(int(.04*sr)),800,5000)*(i%2) for i in range(8)])*.8,
 'typing':np.concatenate([np.r_[bp(rng.standard_normal(int(.012*sr)),2000,7000)*env(int(.012*sr),.001,.004),np.zeros(int(rng.uniform(.06,.14)*sr))] for _ in range(18)]),
 'click':bp(rng.standard_normal(int(.03*sr)),1500,6000)*env(int(.03*sr),.001,.008),
 'drip':tone(600,1500,.18,.06),
 'roll':bp(rng.standard_normal(int(1.9*sr)),150,1200)*np.sin(np.pi*np.linspace(0,1,int(1.9*sr)))*.6,
 'scrape':bp(rng.standard_normal(int(1.6*sr)),900,4000)*np.sin(np.pi*np.linspace(0,1,int(1.6*sr)))*.5,
}
for k in SND:SND[k]=SND[k]/np.max(np.abs(SND[k])+1e-9)
v,vsr=sf.read('/home/claude/paint/final_in.m4a') if False else (None,None)
v,_=sf.read('/home/claude/p2/voice_light.wav');END=74.6;N=int(END*sr)
voice=np.zeros((N,2));voice[:len(v)]=v[:N]
bus=np.zeros(N)
for e in json.load(open('/home/claude/p2/r/sfx.json')):
  s=SND[e['k']];i=int(e['t']*sr);g=10**(e['g']/20)
  j=min(N,i+len(s));bus[i:j]+=s[:j-i]*g
# ducking by voice envelope
vm=np.abs(voice.mean(1));h=int(.01*sr);nb=N//h
ve=np.sqrt((vm[:nb*h].reshape(nb,h)**2).mean(1));vdb=20*np.log10(ve+1e-9)
speech=(vdb>-38).astype(float)
g=np.zeros(nb);cur=0
for i in range(nb):
  tgt=speech[i];cur+= (tgt-cur)*(0.25 if tgt>cur else 0.055);g[i]=cur
gain_db=lerp=None
gdb=4*(1-g)+(-6)*g  # +4 in gaps, -6 under speech
gs=np.repeat(10**(gdb/20),h);gs=np.r_[gs,np.full(N-len(gs),gs[-1])]
bus=bus*gs*10**(2/20)
# voice peak ref: make SFX relative to voice RMS level
vr=np.sqrt(np.mean(voice[voice!=0]**2));bus=bus*vr*2.2
mix=voice+bus[:,None]
mix=np.clip(mix,-1,1)
sf.write('/home/claude/p2/r/mix_raw.wav',mix,sr)
print('voice rms dB',20*np.log10(vr),'bus peak',np.max(np.abs(bus)))
