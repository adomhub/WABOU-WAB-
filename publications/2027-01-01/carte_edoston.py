from PIL import Image, ImageDraw, ImageFont
W,H=1080,1500
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
FR=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
def fit(d,t,fs,maxw,f=F):
    while d.textlength(t,font=f(fs))>maxw: fs-=1
    return fs
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
d.text((W//2,440),"Dear Edoston,",font=F(76),fill=R,anchor="mm")
d.text((W//2,520),"HAPPY NEW YEAR 2027!",font=F(fit(d,"HAPPY NEW YEAR 2027!",78,W-70)),fill=V,anchor="mm")
y=580
d.rounded_rectangle([40,y,1040,y+420],36,fill=V,outline=G,width=8)
d.text((W//2,y+55),"In Ikposso, our language:",font=FR(40),fill=G,anchor="mm")
for k,(ak,en) in enumerate([("Ɩlʋ fɩ ka ɣɛ ooo!","A happy and prosperous new year to you!"),("Ɩlʋ bʋ bʋɛ ka ɣɛ oo","A very happy new year to you")]):
    yy=y+140+k*160
    d.text((W//2,yy),ak,font=F(fit(d,ak,80,900)),fill=B,anchor="mm")
    d.text((W//2,yy+65),en,font=FR(fit(d,en,40,900,FR)),fill=G,anchor="mm")
y+=460
for t,f,c in [("With love and gratitude from Togo,",FR,M),("Alexi and the WABƲƐ family",F,V)]:
    d.text((W//2,y),t,font=f(fit(d,t,48,W-80,f)),fill=c,anchor="mm"); y+=66
d.rectangle([0,1180,W,H],fill=V)
d.text((W//2,1240),"ENSEMBLE, GARDONS",font=F(58),fill=G,anchor="mm")
d.text((W//2,1312),"NOTRE LANGUE VIVANTE !",font=F(58),fill=G,anchor="mm")
d.text((W//2,1375),"Together, let's keep our language alive!",font=FR(fit(d,"Together, let's keep our language alive!",38,W-60,FR)),fill=B,anchor="mm")
d.text((W//2,1440),"adomhub.github.io/WABOU-WAB-/",font=F(40),fill=B,anchor="mm")
im.save('publications/2027-01-01/carte-voeux-edoston.jpg',quality=92)
