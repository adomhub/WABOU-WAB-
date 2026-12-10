import subprocess as sp
cuts=[0,5.16,8.41,12.82,14.60,17.45,23.53,26.27,29.94,33.994]
T=0.8; GAP=1.45; LEAD=1.0; TAIL=6.5
segs=[]
for i in range(9):
    a,b=cuts[i],cuts[i+1]
    out=f"a{i}.wav"
    sp.run(["ffmpeg","-v","error","-y","-i","voix.wav","-af",f"atrim={a}:{b},asetpts=N/SR/TB,atempo={T}",out],check=True)
    d=float(sp.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out]))
    segs.append(d)
# scene durations
dur=[]
for i,d in enumerate(segs):
    x=d+GAP
    if i==0: x+=LEAD
    if i==8: x=d+TAIL
    dur.append(round(x,3))
print(segs,dur,sum(dur))
# voice track: lead silence + seg + gap ...
parts=[];flt=[]
for i in range(9):
    parts+=["-i",f"a{i}.wav"]
    pad=(GAP if i<8 else TAIL)
    pre=int(LEAD*1000) if i==0 else 0
    flt.append(f"[{i}]adelay={pre}|{pre},apad=pad_dur={pad}[s{i}]")
flt.append("".join(f"[s{i}]" for i in range(9))+"concat=n=9:v=0:a=1,loudnorm=I=-14:TP=-1.5[v]")
sp.run(["ffmpeg","-v","error","-y",*parts,"-filter_complex",";".join(flt),"-map","[v]","-ar","44100","voixlente.wav"],check=True)
open("dur.txt","w").write(" ".join(map(str,dur)))
# scenes
with open("list.txt","w") as L:
  for i,d in enumerate(dur):
    fo=0.4
    vf=f"format=yuv420p,loop=-1:1,trim=duration={d},fade=t=in:st=0:d={fo},fade=t=out:st={d-fo}:d={fo}"
    sp.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"/tmp/tuto/c{i}.jpg","-vf",vf,"-r","30","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",f"tmp{i}.mp4"],check=True)
    sp.run(["mv",f"tmp{i}.mp4",f"sc{i}.mp4"]); L.write(f"file sc{i}.mp4\n")
sp.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","list.txt","-c","copy","video.mp4"],check=True)
tot=sum(dur)
# music: loop, low, ducked under voice, fade out
fc=(f"[1]aloop=loop=-1:size=2e9,atrim=0:{tot},volume=0.22,afade=t=in:d=1.5,afade=t=out:st={tot-3}:d=3[m];"
    f"[0]asplit=2[vx][sc];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[md];"
    f"[vx][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
sp.run(["ffmpeg","-v","error","-y","-i","voixlente.wav","-i","/tmp/pres/musique.wav","-filter_complex",fc,"-map","[a]","-ar","44100","mix.wav"],check=True)
sp.run(["ffmpeg","-v","error","-y","-i","video.mp4","-i","mix.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","tuto-proposer-un-mot-voix.mp4"],check=True)
