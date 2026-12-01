from PIL import Image, ImageDraw, ImageFont
W,H=1080,1640
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); D=(0x0e,0x3d,0x21)
Bf=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
Rf=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),V); d=ImageDraw.Draw(im)
logo=Image.open('publications/logo-wabue-w.png').resize((150,150)); im.paste(logo,(60,40),logo)
d.text((240,55),"WABƲƐ",font=Bf(100),fill=G)
c=W//2
d.text((c,280),"L'IKPOSSO APPREND",font=Bf(76),fill=B,anchor="mm")
d.text((c,370),"À ÉCOUTER !",font=Bf(96),fill=G,anchor="mm")
# micro
mx,my=c,560
d.rounded_rectangle([mx-55,my-110,mx+55,my+40],55,fill=G)
d.arc([mx-95,my-60,mx+95,my+90],0,180,fill=B,width=14)
d.line([mx,my+90,mx,my+140],fill=B,width=14); d.line([mx-55,my+140,mx+55,my+140],fill=B,width=14)
for r,col in ((150,(0x2a,0x7a,0x47)),(200,(0x22,0x6b,0x3d))):
    d.arc([mx-r,my-r-20,mx+r,my+r-20],-40,40,fill=col,width=10); d.arc([mx-r,my-r-20,mx+r,my+r-20],140,220,fill=col,width=10)
y=760
for t,f,col in (("1ʳᵉ ÉTAPE RÉUSSIE :",Bf(50),G),("UNE MACHINE A APPRIS",Bf(54),B),("À ÉCOUTER L'IKPOSSO",Bf(54),B)):
    d.text((c,y),t,font=f,fill=col,anchor="mm"); y+=70
y+=20
d.rounded_rectangle([70,y,W-70,y+150],30,fill=D)
d.text((c,y+48),"BIENTÔT : TU PARLES IKPOSSO,",font=Bf(40),fill=B,anchor="mm")
d.text((c,y+105),"TON TÉLÉPHONE ÉCRIT !",font=Bf(40),fill=G,anchor="mm")
y+=200
d.text((c,y),"À notre connaissance, aucune langue du Togo",font=Rf(32),fill=B,anchor="mm")
d.text((c,y+44),"n'a encore sa dictée vocale.",font=Rf(32),fill=B,anchor="mm")
d.text((c,y+100),"Données : WAXAL (Google Research) · Université du Ghana",font=Rf(24),fill=(200,220,205),anchor="mm")
d.rectangle([0,H-300,W,H],fill=D)
d.text((c,H-250),"ENSEMBLE, GARDONS",font=Bf(52),fill=G,anchor="mm")
d.text((c,H-190),"NOTRE LANGUE VIVANTE !",font=Bf(52),fill=G,anchor="mm")
yy=H-125
for l in ["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]:
    d.text((c,yy),l,font=Bf(28),fill=B,anchor="mm"); yy+=34
im.save('publications/2026-12-01/dictee-ecoute.jpg',quality=92)
print(y)
