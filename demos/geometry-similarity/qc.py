"""one sheet per 70 s (a frame every 1.75 s) and the biggest jumps between neighbouring frames"""
import subprocess,numpy as np,sys
k=int(sys.argv[1]);a=k*70;f='film/full.mp4'
r=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(a),'-t','70','-i',f,'-vf','scale=320:180','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
x=np.frombuffer(r,np.uint8).reshape(-1,180,320).astype(np.int16);d=np.abs(np.diff(x,axis=0));m=(d>28).mean((1,2))*100
j=[(round(float(m[i]),2),round((i+1)/25+a-2,2)) for i in range(1,len(m)-1) if m[i]>.35 and m[i]>3*max(m[i-1],m[i+1],.05)]
print(k,'jumps (% of picture, second of voice):',sorted(j,reverse=True)[:12])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a+.9),'-t','70','-i',f,'-vf','fps=1/1.75,scale=480:-1,tile=6x7','-frames:v','1','-q:v','3',f'qc{k}.jpg'])
