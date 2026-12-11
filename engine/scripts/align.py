import numpy as np,soundfile as sf,librosa
def feat(f):
  y,sr=sf.read(f)
  if y.ndim>1: y=y.mean(1)
  y=librosa.resample(y,orig_sr=sr,target_sr=16000)
  M=librosa.feature.mfcc(y=y,sr=16000,n_mfcc=20,hop_length=160,n_fft=512)[1:]
  M=(M-M.mean(1,keepdims=True))/(M.std(1,keepdims=True)+1e-9)
  return M
A=feat('/home/claude/paint/cut.wav');B=feat('/home/claude/paint/he.wav')
D,wp=librosa.sequence.dtw(A,B,metric='cosine',step_sizes_sigma=np.array([[1,1],[0,1],[1,0]]),weights_mul=np.array([1,1,1]))
wp=wp[::-1]
# map A frame -> B frame (first)
m=np.full(A.shape[1],-1)
for a,b in wp:
  if m[a]<0: m[a]=b
np.save('/home/claude/paint/map.npy',m)
W=[l.split() for l in open('/home/claude/paint/words.txt')]
out=[]
for s,e,w in W:
  s,e=float(s),float(e)
  bs=m[min(int(s*100),len(m)-1)]/100; be=m[min(int(e*100),len(m)-1)]/100
  out.append((bs,be,w,be-bs,e-s))
  flag='  <-- REMOVED?' if (be-bs)<0.35*(e-s) else ''
  print(f"{s:6.2f} -> {bs:6.2f}-{be:6.2f} {w} dur {e-s:.2f}->{be-bs:.2f}{flag}")
with open('/home/claude/paint/words_he.txt','w') as f:
  for bs,be,w,_,_ in out: f.write(f"{bs:.2f} {be:.2f} {w}\n")
