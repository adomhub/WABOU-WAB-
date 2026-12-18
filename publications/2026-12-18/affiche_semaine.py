from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
I_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,250],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((170,170)); im.paste(logo,(50,40),logo)
d.text((250,45),"WABƲƐ",font=B_(120),fill=G); d.text((256,190),"Culture Akposso · Togo & Ghana",font=R_(34),fill=B)
d.rectangle([0,250,W,266],fill=G)
d.text((W//2,340),"LA SEMAINE AKPOSSO",font=B_(62),fill=V,anchor="mm")
d.text((W//2,420),"compte 5 jours, pas 7 !",font=B_(46),fill=M,anchor="mm")
days=[("Ɩmlɛ",""),("Ɛkpɛ","jour sans travail"),("Ɛwlɛ",""),("Ɛɣla",""),("Ɛva","jour d'Ɩwolowʋ, le dieu du ciel")]
y=500
for i,(n,note) in enumerate(days):
    d.rounded_rectangle([90,y,990,y+120],26,fill=B,outline=V,width=4)
    d.ellipse([115,y+20,195,y+100],fill=V); d.text((155,y+60),str(i+1),font=B_(46),fill=G,anchor="mm")
    if note:
        d.text((230,y+38),n,font=B_(52),fill=V,anchor="lm"); d.text((232,y+90),note,font=R_(30),fill=M,anchor="lm")
    else:
        d.text((230,y+60),n,font=B_(58),fill=V,anchor="lm")
    y+=140
y+=10
d.text((W//2,y+10),"Ce cycle rythme encore nos marchés.",font=R_(38),fill=N,anchor="mm")
d.text((W//2,y+60),"Source : Père Müller, revue Anthropos (1907)",font=R_(28),fill=N,anchor="mm")
y+=110
d.rounded_rectangle([70,y,1010,y+230],30,fill=V)
d.text((W//2,y+60),"Et aujourd'hui, quel jour akposso",font=I_(40),fill=G,anchor="mm")
d.text((W//2,y+115),"sommes-nous ?",font=I_(40),fill=G,anchor="mm")
d.text((W//2,y+180),"Demande à un ancien et dis-le en commentaire !",font=B_(30),fill=B,anchor="mm")
print(y+230)
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-18/semaine-akposso-5-jours.jpg',quality=92)
