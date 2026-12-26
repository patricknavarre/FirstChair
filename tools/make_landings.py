"""Splits a file of several landings into one-second slots in a single MP3: python3 make_landings.py in.wav ../sfx/land.mp3"""
import subprocess,sys,numpy as np
SR=48000;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
a=abs(x).max(1);n=480;e=np.array([a[i:i+n].max() for i in range(0,len(a),n)]);on=e>.012;S=[];i=0
while i<len(on):
    if on[i]:
        j=i;q=0
        while j<len(on) and q<25:q=0 if on[j] else q+1;j+=1
        if e[i:j].max()>.08:S.append((max(0,i-1)*n,(j-q+6)*n))
        i=j
    else:i+=1
out=np.zeros((len(S)*SR,2),np.float32)
for k,(p,q) in enumerate(S):
    y=x[p:min(q,p+int(.93*SR))].copy();f=min(len(y),2400);y[-f:]*=np.linspace(1,0,f)[:,None];out[k*SR+960:k*SR+960+len(y)]=y
    print(k+1,'from %.2f s, %.2f long, peak %.1f dB'%(p/SR,len(y)/SR,20*np.log10(abs(y).max())))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','160k','-map_metadata','-1',sys.argv[2]],input=out.astype('<f4').tobytes(),check=True)
