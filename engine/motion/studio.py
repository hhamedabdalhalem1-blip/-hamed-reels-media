import numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
R=48000
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','voice2.wav','-af','equalizer=f=170:t=q:w=1:g=1.5,equalizer=f=380:t=q:w=1.2:g=-2,equalizer=f=4200:t=q:w=1.1:g=2.5,treble=g=2.5:f=9500,deesser=i=0.4:m=0.5:f=0.5','s0.wav'])
x,_=sf.read('s0.wav');import soundfile;n=int((soundfile.info("voice2.wav").duration+.05+4.3)*R)
x=np.concatenate([np.zeros(2400),x]);x=np.pad(x,(0,n-len(x)))
# warm saturation blended low
k=2.2;x=.82*x+.18*np.tanh(k*x)/np.tanh(k)*.8
rng=np.random.default_rng(11);L=int(.75*R);t=np.arange(L)/R
def ir(seed):
    r=np.random.default_rng(seed);h=np.zeros(L)
    for i in range(9):h[int((.011+.0045*i+r.uniform(0,.003))*R)]+=r.choice([-1,1])*.75*.82**i
    tail=r.standard_normal(L)*np.exp(-6.9*t/.6);tail[:int(.022*R)]=0
    tail/=np.sqrt((tail**2).sum());h/=np.sqrt((h**2).sum());h=.5*h+.85*tail
    return sosfilt(butter(2,[320,6500],'band',fs=R,output='sos'),h)
wet=np.stack([fftconvolve(x,ir(s))[:n] for s in(1,2)],1)
rms=lambda a:np.sqrt(np.mean(a[int(1*R):int(24*R)]**2))
wet*=rms(x)/rms(wet)*10**(-15/20)
y=np.stack([x,x],1)+wet
sf.write('s1.wav',y/abs(y).max()*.7,R)
