import subprocess as sp
cuts=[0,7.75,20.85,33.44,52.2,64.8,75.25,80.9,87.15,91.686]
T=1.2; GAP=0.45; LEAD=0.6; TAIL=5.5
def dur(f): return float(sp.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
segs=[]
for i in range(9):
    a,b=cuts[i],cuts[i+1]
    af=(f"atrim={a}:{b},asetpts=N/SR/TB,"
        "silenceremove=start_periods=1:start_threshold=-38dB:start_silence=0.08,"
        "areverse,silenceremove=start_periods=1:start_threshold=-38dB:start_silence=0.12,areverse,"
        "silenceremove=stop_periods=-1:stop_duration=0.35:stop_threshold=-38dB:stop_silence=0.3,"
        f"atempo={T}")
    sp.run(["ffmpeg","-v","error","-y","-i","voix.wav","-af",af,f"a{i}.wav"],check=True)
    segs.append(dur(f"a{i}.wav"))
D=[]
for i,d in enumerate(segs):
    x=d+(TAIL if i==8 else GAP)+(LEAD if i==0 else 0); D.append(round(x,3))
print([round(s,2) for s in segs],D,round(sum(D),1))
parts=[];flt=[]
for i in range(9):
    parts+=["-i",f"a{i}.wav"]; pre=int(LEAD*1000) if i==0 else 0
    flt.append(f"[{i}]adelay={pre}|{pre},apad=pad_dur={TAIL if i==8 else GAP}[s{i}]")
flt.append("".join(f"[s{i}]" for i in range(9))+"concat=n=9:v=0:a=1,highpass=f=70,loudnorm=I=-14:TP=-1.5[v]")
sp.run(["ffmpeg","-v","error","-y",*parts,"-filter_complex",";".join(flt),"-map","[v]","-ar","44100","voixfinale.wav"],check=True)
with open("list.txt","w") as L:
  for i,d in enumerate(D):
    vf=f"format=yuv420p,loop=-1:1,trim=duration={d},fade=t=in:st=0:d=0.35,fade=t=out:st={d-0.35}:d=0.35"
    sp.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"c{i}.jpg","-vf",vf,"-r","30","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",f"tmp{i}.mp4"],check=True)
    sp.run(["mv",f"tmp{i}.mp4",f"sc{i}.mp4"]); L.write(f"file sc{i}.mp4\n")
sp.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","list.txt","-c","copy","video.mp4"],check=True)
sp.run(["ffmpeg","-v","error","-y","-i","video.mp4","-i","voixfinale.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","donne-ta-voix.mp4"],check=True)
print(dur("donne-ta-voix.mp4"))
