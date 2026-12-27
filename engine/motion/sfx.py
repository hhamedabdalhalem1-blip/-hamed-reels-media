import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
R=48000;N=int(30.7*R);V=0;m=np.zeros((N,2));rng=np.random.default_rng(3)
def add(x,t,g,pan=0):
    i=int((t+V)*R);
    if i<0:x=x[-i:];i=0
    x=x[:N-i];m[i:i+len(x),0]+=x*g*(1-pan*.4);m[i:i+len(x),1]+=x*g*(1+pan*.4)
def whoosh(d,lo=300,hi=2600):
    n=int(d*R);x=rng.standard_normal(n);p=np.linspace(0,1,n);o=np.zeros(n);K=12
    for k in range(K):
        f=lo*(hi/lo)**(k/(K-1));b=sosfilt(butter(2,[f*.8,f*1.25],'band',fs=R,output='sos'),x);o+=b*np.exp(-((p-(k+.5)/K)/.13)**2)
    o*=np.sin(np.pi*p)**1.5;return o/abs(o).max()
def pop(f=520):
    t=np.arange(int(.12*R))/R;return np.sin(2*np.pi*(f*t+f*.9*.02*(1-np.exp(-t/.02))))*np.exp(-t/.028)*np.minimum(1,t/.002)
def tick():
    t=np.arange(int(.04*R))/R;return (np.sin(2*np.pi*2400*t)+.4*rng.standard_normal(len(t)))*np.exp(-t/.006)*.6
def imp():
    t=np.arange(int(.6*R))/R;x=np.sin(2*np.pi*(52*t+1.6*(1-np.exp(-t/.05))))*np.exp(-t/.17);k=rng.standard_normal(len(t))*np.exp(-t/.015)*.25;return x+sosfilt(butter(2,1800,'low',fs=R,output='sos'),k)
def chime(fs=(1046,1568,2093)):
    t=np.arange(int(1.3*R))/R;o=0
    for i,f in enumerate(fs):
        d=int(i*.07*R);y=np.sin(2*np.pi*f*t)*np.exp(-t/.33)*np.minimum(1,t/.004);o=o+np.concatenate([np.zeros(d),y])[:len(t)]
    return o/abs(o).max()
def wood():
    t=np.arange(int(.15*R))/R;return (np.sin(2*np.pi*340*t)+.6*np.sin(2*np.pi*810*t))*np.exp(-t/.022)*.7
def scr():
    t=np.arange(int(.8*R))/R;x=rng.standard_normal(len(t))*(.5+.5*np.sign(np.sin(2*np.pi*26*t)));x=sosfilt(butter(2,[900,3000],'band',fs=R,output='sos'),x);return x/abs(x).max()*np.sin(np.pi*t/.8)
def ok(): return chime((880,1318))
def bad():
    t=np.arange(int(.25*R))/R;return np.sin(2*np.pi*(190-90*t)*t)*np.exp(-t/.09)
def buzz(d):
    t=np.arange(int(d*R))/R;x=np.sign(np.sin(2*np.pi*95*t))*.4+rng.standard_normal(len(t))*.5;x=sosfilt(butter(2,[500,2800],'band',fs=R,output='sos'),x)*(.7+.3*np.sin(2*np.pi*24*t));return x/abs(x).max()*np.minimum(1,np.minimum(t/.05,(d-t)/.08))
def hiss(d):
    t=np.arange(int(d*R))/R;x=sosfilt(butter(2,[2500,7500],'band',fs=R,output='sos'),rng.standard_normal(len(t)));return x/abs(x).max()*np.sin(np.pi*t/d)**.5*(.8+.2*np.sin(2*np.pi*7*t))
for t in(2.32,12.84,26.62):add(whoosh(.55,250,3200),t-.1,.55)
for t in(1.3,3.52,4.74,7.3,8.38,14.32,15.26,17.94,19.34,21.54,23.74):add(whoosh(.36,400,2200),t-.06,.34)
add(whoosh(1.0,300,1500),0,.16)
for t in(.76,5.28,6.4,7.68,10.03,10.41,11.51,12.1,16.95,18.18,18.3,18.8,21.7,21.95,25.2,26.72,27.8):add(pop(),t,.3)
for t in(3.6,4.22,4.32,6.3,7.12,7.45,8.12):add(wood(),t,.36)
for t in(2.42,12.95,24.95):add(imp(),t,.24)
add(bad(),1.62,.4);add(bad(),20.35,.36)
add(buzz(.5),6.6,.13);add(buzz(.3),7.8,.12);add(buzz(1.1),10.0,.13);add(buzz(.9),11.15,.14)
add(hiss(.9),14.4,.12);add(hiss(2.2),15.4,.12);add(whoosh(1.0,1200,6000),22.45,.26);add(wood(),23.75,.3)
for t in(12.45,17.5,20.8,23.45):add(ok(),t,.19)
add(chime(),24.97,.15);add(whoosh(.8,200,900),25.5,.3);add(wood(),26.28,.5)
for i in range(10):add(tick(),28.05+i*.05,.14,(-1)**i*.4)
add(chime(),28.6,.22)
wavfile.write('sfx.wav',R,(np.clip(m*.6,-1,1)*32767).astype(np.int16))
