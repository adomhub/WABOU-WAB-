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
d.text((W//2,318),"Chers frères et sœurs admins,",font=B_(52),fill=V,anchor="mm")
d.text((W//2,380),"recevez mes salutations respectueuses.",font=B_(38),fill=V,anchor="mm")
d.text((W//2,438),"WABƲƐ grandit : j'ai besoin de vous !",font=B_(38),fill=M,anchor="mm")
y=485
d.rounded_rectangle([60,y,1020,y+505],26,fill=B,outline=V,width=4)
d.text((90,y+45),"Une tâche pour chacun :",font=B_(42),fill=V,anchor="lm")
for i,t in enumerate(["1) Accueillir les nouveaux membres","2) Partager les publications WABƲƐ","3) Un mot ou un conte d'un ancien","     chaque semaine","4) Animer le proverbe"]):
    d.text((100,y+105+i*58),t,font=R_(38),fill=N,anchor="lm")
d.text((W//2,y+415),"Et proposez votre programme de la semaine",font=B_(33),fill=M,anchor="mm")
d.text((W//2,y+460),"selon vos disponibilités.",font=B_(33),fill=M,anchor="mm")
y+=530
d.rounded_rectangle([60,y,1020,y+230],26,fill=B,outline=V,width=4)
d.text((90,y+45),"L'association WABƲƐ",font=B_(42),fill=V,anchor="lm")
d.text((100,y+115),"Je cherche 2 à 6 membres",font=R_(38),fill=N,anchor="lm")
d.text((100,y+165),"fondateurs pour former le bureau.",font=R_(38),fill=N,anchor="lm")
y+=250
d.rounded_rectangle([60,y,1020,y+300],26,fill=V)
d.text((W//2,y+45),"Répondez avant le dimanche 21 déc. :",font=B_(36),fill=G,anchor="mm")
for k,(mk,col,t) in enumerate([("✓",(0x2E,0xA0,0x4E),"« Je reste admin, tâche n° … »"),("✓",(0x2E,0xA0,0x4E),"« Je veux être fondateur »"),("✗",(0xD9,0x3B,0x3B),"« Je préfère me retirer »")]):
    yy0=y+110+k*60
    d.ellipse([110,yy0-24,158,yy0+24],fill=col); d.text((134,yy0),mk,font=B_(34),fill=B,anchor="mm")
    d.text((180,yy0),t,font=B_(36),fill=B,anchor="lm")
print(y+300)
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-18/message-aux-admins.jpg',quality=92)
