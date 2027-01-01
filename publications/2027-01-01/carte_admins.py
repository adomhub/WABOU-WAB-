from PIL import Image, ImageDraw, ImageFont
W,H=1080,1700
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
FR=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
def fit(d,t,fs,maxw,f=F):
    while d.textlength(t,font=f(fs))>maxw: fs-=1
    return fs
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
d.text((W//2,440),"Chers admins du groupe,",font=F(fit(d,"Chers admins du groupe,",76,W-70)),fill=R,anchor="mm")
d.text((W//2,520),"BONNE ANNÉE 2027 !",font=F(fit(d,"BONNE ANNÉE 2027 !",78,W-70)),fill=V,anchor="mm")
y=580
L=[("Ɩlʋ bʋ bʋɛ ka mɩ oo","Bonne année à vous"),("Ɩlʋ fɩ ka ɔlʋ nɔ lʋ ooo","Heureuse nouvelle année à chacun"),("Ɩwolowʋ kɔ dʋ dʋ mɩ oo","Que Dieu soit avec vous")]
d.rounded_rectangle([40,y,1040,y+110+len(L)*150],36,fill=V,outline=G,width=8)
d.text((W//2,y+55),"En ikposso, notre langue :",font=FR(40),fill=G,anchor="mm")
fs=min(fit(d,ak,72,900) for ak,_ in L)
for k,(ak,fr) in enumerate(L):
    yy=y+135+k*150
    d.text((W//2,yy),ak,font=F(fs),fill=B,anchor="mm")
    d.text((W//2,yy+60),fr,font=FR(40),fill=G,anchor="mm")
y+=110+len(L)*150+60
for t,f,c in [("Merci pour votre aide et votre fidélité",FR,M),("dans le groupe WABƲƐ en 2026 !",FR,M),("Alexi et la famille WABƲƐ",F,V)]:
    d.text((W//2,y),t,font=f(fit(d,t,46,W-80,f)),fill=c,anchor="mm"); y+=64
d.rectangle([0,1420,W,H],fill=V)
d.text((W//2,1490),"ENSEMBLE, GARDONS",font=F(58),fill=G,anchor="mm")
d.text((W//2,1562),"NOTRE LANGUE VIVANTE !",font=F(58),fill=G,anchor="mm")
d.text((W//2,1635),"adomhub.github.io/WABOU-WAB-/",font=F(40),fill=B,anchor="mm")
im.save('publications/2027-01-01/carte-voeux-admins.jpg',quality=92)
print(y)
