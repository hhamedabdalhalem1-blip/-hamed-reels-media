import sys,numpy as np,soundfile as sf
y,sr=sf.read(sys.argv[1]); h=int(sr*0.02)
n=len(y)//h; r=np.sqrt((y[:n*h].reshape(n,h)**2).mean(1)+1e-12); db=20*np.log10(r)
print("pct",[round(np.percentile(db,p),1) for p in (5,10,20,30,50,70,90)])
s=''.join('#' if d>-30 else ('+' if d>-40 else ('.' if d>-48 else ' ')) for d in db)
for i in range(0,n,250): print(f"{i*0.02:6.1f} {s[i:i+250]}")
