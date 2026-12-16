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
# grains de fonio
import random; random.seed(7)
for _ in range(260):
    x=random.randint(60,1020); y=random.randint(300,560); r=random.randint(4,9)
    d.ellipse([x-r,y-r*0.7,x+r,y+r*0.7],fill=(0xD9,0xA4,0x3A) if random.random()<.6 else (0xC8,0x8E,0x2E))
d.rounded_rectangle([90,370,990,500],30,fill=V)
d.text((W//2,435),"Un savoir caché ne nourrit personne",font=B_(38),fill=G,anchor="mm")
lines=[('',R_,20,N),("Le savoir de nos ancêtres est comme",R_,40,N),("des semences de fonio dans un grenier.",B_,40,V),("",R_,20,N),
("Si on ne les sème pas, elles ne",R_,40,N),("nourrissent personne. Avec le temps,",R_,40,N),("elles s'abîment, et un jour",R_,40,N),("plus personne ne sait les cultiver.",B_,40,M)]
y=700
for t,f,s,c in lines:
    if t: d.text((W//2,y),t,font=f(s),fill=c,anchor="mm")
    y+=66 if t else 36
y+=30
d.rounded_rectangle([70,y,1010,y+330],30,fill=B,outline=V,width=4)
d.text((W//2,y+60),"Un savoir ne vit que s'il passe",font=I_(40),fill=V,anchor="mm")
d.text((W//2,y+115),"de la bouche à l'oreille,",font=I_(40),fill=V,anchor="mm")
d.text((W//2,y+170),"de la main à la main.",font=I_(40),fill=V,anchor="mm")
d.text((W//2,y+255),"Semons-le : parlons ikposso à nos enfants !",font=B_(34),fill=M,anchor="mm")
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-16/semences-du-savoir.jpg',quality=92); print(y+330)
