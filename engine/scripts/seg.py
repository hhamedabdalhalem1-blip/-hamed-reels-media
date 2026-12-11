import sys,numpy as np,soundfile as sf
y,sr=sf.read(sys.argv[1]); h=int(sr*0.01); n=len(y)//h
db=20*np.log10(np.sqrt((y[:n*h].reshape(n,h)**2).mean(1))+1e-9)
db=np.convolve(db,np.ones(3)/3,'same')
th=float(sys.argv[2]) if len(sys.argv)>2 else -40
sp=db>th
# close gaps <0.18s
segs=[];i=0
while i<n:
  if sp[i]:
    j=i
    while True:
      while j<n and sp[j]: j+=1
      k=j
      while k<n and not sp[k] and k-j<18: k+=1
      if k<n and sp[k] and k-j<18: j=k
      else: break
    segs.append([i/100,j/100]); i=j
  else: i+=1
segs=[s for s in segs if s[1]-s[0]>=0.06]
for a,b in segs: print(f"{a:.2f} {b:.2f} {b-a:.2f} peak={db[int(a*100):int(b*100)].max():.0f}")
