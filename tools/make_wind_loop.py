"""Turns a wind recording into a seamless loop: python3 make_wind_loop.py wind.wav ../sfx/wind.mp3
The end is faded into the start over six seconds, then a little of the loop is repeated either side so the MP3's own padding never lands on
the join. Loop from 0.25 s for the length it prints."""
import subprocess,sys,numpy as np
SR,FADE,PAD,SKIP=48000,6.0,.25,1.5
src,out=sys.argv[1:3]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
x=x[int(SKIP*SR):-int(.2*SR)];f=int(FADE*SR);L=len(x)-f;y=x[:L].copy();t=np.linspace(0,np.pi/2,f)[:,None]
y[:f]=x[:f]*np.sin(t)+x[L:L+f]*np.cos(t);p=int(PAD*SR);y=np.concatenate([y[-p:],y,y[:p+SR//10]])
raw=y.astype('<f4').tobytes()
g=float(sys.argv[3]) if len(sys.argv)>3 else 18.0
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'volume={g}dB','-c:a','libmp3lame','-b:a','160k','-map_metadata','-1',out],input=raw,check=True)
print('loop length',L/SR)
