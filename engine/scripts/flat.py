import sys,numpy as np,soundfile as sf,librosa
y,sr=sf.read(sys.argv[1]); y=librosa.resample(y,orig_sr=sr,target_sr=16000); sr=16000
hop=160
M=librosa.power_to_db(librosa.feature.melspectrogram(y=y,sr=sr,n_fft=512,hop_length=hop,n_mels=40,fmax=5000))
C=librosa.feature.mfcc(S=M,n_mfcc=12)[1:]
from scipy.ndimage import uniform_filter1d
C=uniform_filter1d(C,5,axis=1)
e=M.max(0); n=C.shape[1]
W=15
score=np.full(n,99.)
for i in range(n-W):
  blk=C[:,i:i+W]; score[i]=np.sqrt(((blk-blk.mean(1,keepdims=True))**2).sum(0)).mean()
loud=e>np.percentile(e,55)
print('score pct',np.percentile(score[loud],[5,10,20,50]).round(1))
th=float(sys.argv[2])
flat=np.zeros(n,bool)
for i in range(n-W):
  if score[i]<th and loud[i:i+W].all(): flat[i:i+W]=True
i=0
while i<n:
  if flat[i]:
    j=i
    while j<n and flat[j]: j+=1
    if j-i>=20: print(f"{i/100:.2f}-{j/100:.2f} dur={(j-i)/100:.2f} minscore={score[i:j].min():.1f}")
    i=j
  else: i+=1
