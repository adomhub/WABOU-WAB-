from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,250],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((170,170)); im.paste(logo,(50,40),logo)
d.text((250,45),"WABƲƐ",font=B_(120),fill=G); d.text((256,190),"Culture Akposso · Togo & Ghana",font=R_(34),fill=B)
d.rectangle([0,250,W,266],fill=G)
d.text((W//2,320),"10 QUESTIONS",font=B_(58),fill=V,anchor="mm")
d.text((W//2,380),"à poser à nos anciens",font=B_(42),fill=M,anchor="mm")
Q=[("Que faisaient tes grands-parents","que plus personne ne fait ?"),
("Quels mots disaient-ils que","les jeunes ne comprennent plus ?"),
("Quelles fêtes ou cérémonies",'ont disparu ?'),
("Quels chants ou quelles danses","ne se font plus ?"),
("Quels interdits respectait-on","autrefois ?"),
("Quelles plantes soignaient,","et comment ?"),
("Que cultivait-on et que","mangeait-on autrefois ?"),
("Quels métiers anciens ont disparu ?","(forgeron, potier, tisserand…)"),
("Comment réglait-on les","conflits au village ?"),
("Quel conte ou quel proverbe","t'a raconté ton grand-père ?")]
y=410
for i,(a,b) in enumerate(Q):
    d.rounded_rectangle([50,y,1030,y+100],20,fill=B,outline=V,width=3)
    d.ellipse([66,y+22,122,y+78],fill=V); d.text((94,y+50),str(i+1),font=B_(30 if i<9 else 26),fill=G,anchor="mm")
    d.text((140,y+30),a,font=B_(33),fill=N,anchor="lm"); d.text((140,y+72),b,font=B_(33),fill=N,anchor="lm")
    y+=104
d.text((W//2,y+20),"Enregistre la réponse (avec l'accord de",font=B_(30),fill=M,anchor="mm")
d.text((W//2,y+58),"l'ancien) et envoie-la à WABƲƐ.",font=B_(30),fill=M,anchor="mm")
print(y+80)
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-18/10-questions-aux-anciens.jpg',quality=92)
