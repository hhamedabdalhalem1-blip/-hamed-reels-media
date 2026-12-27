import numpy as np,soundfile as sf,subprocess
from nara_wpe.wpe import wpe
from nara_wpe.utils import stft,istft
R=48000;x,_=sf.read('raw.wav')
Y=stft(x[None],size=2048,shift=512);Z=wpe(Y.transpose(2,0,1),taps=12,delay=3,iterations=5).transpose(1,2,0)
w=istft(Z,size=2048,shift=512)[0][:len(x)];sf.write('w0.wav',w,R)
subprocess.run('../reel/df -D -o o99 w0.wav',shell=True);b,_=sf.read('o99/w0.wav');b=np.pad(b,(0,max(0,len(x)-len(b))))[:len(x)];sf.write('dry.wav',b,R)
