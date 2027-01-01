from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
FR=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
VOEUX=[("Ɩlʋ bʋ bʋɛ !","Bonne année !"),("Ɩlʋ bʋ bʋɛ ka ɣɛ oo","Très bonne année à toi"),("Ɩlʋ bʋ bʋɛ ka mɩ oo","Bonne année à vous"),("Ɩlʋ fɩ ka ɣɛ ooo","Bonne et heureuse année à toi"),("Ɩlʋ fɩ ka mɩ oo","Nouvelle année à vous"),("Ɩlʋ fɩ ka ɔlʋ nɔ lʋ ooo","Heureuse nouvelle année à chacun"),("Ɩwolowʋ kɔ dʋ dʋ mɩ oo","Que Dieu soit avec vous")]
REP=("Ɣooo ébé né kɔ tsɩ bé tʋwʋ ooo","Ouiii, qu'une nouvelle année nous revienne encore")
def fit(d,t,fs,maxw,f=F):
    while d.textlength(t,font=f(fs))>maxw: fs-=1
    return fs
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
    d.text((W//2,440),"LEÇON DU JOUR",font=F(56),fill=R,anchor="mm")
    t="Souhaiter la bonne année"; d.text((W//2,520),t,font=F(fit(d,t,72,W-70)),fill=V,anchor="mm")
    d.text((W//2,600),"en ikposso",font=F(72),fill=V,anchor="mm")
    y=660
    for ak,fr in VOEUX:
        d.rounded_rectangle([40,y,1040,y+140],28,fill=B,outline=V,width=4)
        d.text((W//2,y+50),ak,font=F(fit(d,ak,56,920)),fill=V,anchor="mm")
        d.text((W//2,y+105),fr,font=FR(fit(d,fr,40,920,FR)),fill=M,anchor="mm"); y+=158
    y+=20
    d.text((W//2,y+10),"Et pour répondre aux vœux :",font=F(48),fill=R,anchor="mm"); y+=50
    d.rounded_rectangle([40,y,1040,y+170],28,fill=G,outline=R,width=6)
    d.text((W//2,y+60),REP[0],font=F(fit(d,REP[0],56,920)),fill=V,anchor="mm")
    d.text((W//2,y+125),REP[1],font=FR(fit(d,REP[1],38,920,FR)),fill=M,anchor="mm"); y+=200
    d.text((W//2,y+15),"Tous ces vœux sont dans le dictionnaire WABƲƐ",font=F(fit(d,"Tous ces vœux sont dans le dictionnaire WABƲƐ",38,W-70)),fill=V,anchor="mm"); y+=60
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=F(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=F(60),fill=G,anchor="mm")
    yy=y+215
    for l in ["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","Groupe : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ","Chaîne : whatsapp.com/channel/0029VbAKwfT1dAw8pG2amk3u"]:
        d.text((W//2,yy),l,font=F(fit(d,l,38,W-50)),fill=B,anchor="mm"); yy+=54
    return im,yy+20
im,h=dessiner(5000); im,_=dessiner(h); print(h); im.save('publications/2027-01-01/voeux-en-ikposso.jpg',quality=92)
