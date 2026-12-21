from PIL import Image, ImageDraw, ImageFont
W,H=1080,1950
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,260],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((180,180)); im.paste(logo,(50,40),logo)
d.text((260,45),"WABƲƐ",font=B_(130),fill=G); d.text((266,200),"Culture Akposso · Togo & Ghana",font=R_(34),fill=B)
d.rectangle([0,260,W,278],fill=G)
d.text((W//2,350),"PRÊTE TA VOIX",font=B_(92),fill=V,anchor="mm")
d.text((W//2,450),"À WABƲƐ !",font=B_(92),fill=V,anchor="mm")
d.text((W//2,540),"Pour qu'un jour le téléphone",font=R_(40),fill=N,anchor="mm")
d.text((W//2,592),"écrive l'ikposso quand on parle",font=R_(40),fill=N,anchor="mm")
d.rounded_rectangle([60,640,1020,770],30,fill=V)
d.text((W//2,685),"Déjà 18 mots sur 29 compris",font=B_(46),fill=G,anchor="mm")
d.text((W//2,738),"avec nos voix du Togo",font=R_(38),fill=B,anchor="mm")
steps=[("Ouvre le site WABƲƐ","(lien en bas)"),("Sur l'accueil : « Voix akposso »","appuie sur « Je dis un mot ou une phrase »"),("Dis une phrase en ikposso","et écris-la (avec ton accord)"),("Alexi écoute et valide","ta voix aide toute la famille")]
y=820
for i,(t1,t2) in enumerate(steps,1):
    d.ellipse([70,y,170,y+100],fill=G); d.text((120,y+50),str(i),font=B_(60),fill=V,anchor="mm")
    d.text((200,y+12),t1,font=B_(44),fill=V); d.text((200,y+66),t2,font=R_(32),fill=N)
    y+=150
d.text((W//2,y+20),"Jeunes, anciens, de tous les villages :",font=B_(40),fill=M,anchor="mm")
d.text((W//2,y+75),"chaque voix compte !",font=B_(48),fill=M,anchor="mm")
print(y+110, H-400)
d.rectangle([0,H-400,W,H],fill=V)
d.text((W//2,H-345),"ENSEMBLE, GARDONS",font=B_(54),fill=G,anchor="mm")
d.text((W//2,H-280),"NOTRE LANGUE VIVANTE !",font=B_(54),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-200
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-21/prete-ta-voix.jpg',quality=92)
