import subprocess,numpy as np,soundfile as sf,json
R=48000
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','dry.wav','-af','highpass=f=75,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3500:t=q:w=1.5:g=2,deesser=i=0.35:m=0.5:f=0.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,treble=g=-1.5:f=5000','clean2.wav'])
x,_=sf.read('clean2.wav');raw,_=sf.read('dry.wav');raw[int(30.33*48000):int(31.75*48000)]=0
h=int(.005*R);n=int(.015*R)
env=lambda y:np.array([20*np.log10(np.sqrt(np.mean(y[max(0,i-n//2):i+n//2]**2))+1e-9) for i in range(0,len(y),h)])
E=env(raw)
# speech regions between 6.9 and 40.2
S=[];on=False
for i,e in enumerate(E):
    t=i*h/R
    if not 3.8<t<40.95:continue
    if e>-40 and not on:on=True;a=t
    if e<=-40 and on:on=False;S.append([a,t])
if on:S.append([a,40.95])
M=[S[0]]
for s in S[1:]:
    if s[0]-M[-1][1]<.13:M[-1][1]=s[1]
    else:M.append(s)
M=[m for m in M if m[1]-m[0]>.1]
for m in M:
    while E[int(m[0]*R/h)-1]>-49 and m[0]>0:m[0]-=.005
    k=m[1]
    while E[min(len(E)-1,int(m[1]*R/h)+1)]>-49 and m[1]-k<.15:m[1]+=.005
    m[0]-=.02;m[1]+=.02
for i in range(1,len(M)):
    if M[i][0]<M[i-1][1]:c=(M[i][0]+M[i-1][1])/2;M[i][0]=M[i-1][1]=c
out=[];mp=[];pos=0;f=int(.012*R)
rms=[20*np.log10(np.sqrt(np.mean(x[int(a*R):int(b*R)]**2))) for a,b in M];med=np.median(rms)
for (a,b),r in zip(M,rms):
    y=x[int(a*R):int(b*R)].copy()*10**(np.clip(med-r,-4,4)*.8/20);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    mp.append((round(a,3),round(b,3),round(pos/R,3)));out+= [y,np.zeros(int(.05*R))];pos+=len(y)+int(.05*R)
y=np.concatenate(out[:-1]);sf.write('cut2.wav',y,R)
json.dump(mp,open('map.json','w'));print(len(M),mp,len(y)/R)
