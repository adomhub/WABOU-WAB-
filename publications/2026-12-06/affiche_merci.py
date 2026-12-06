from PIL import Image, ImageDraw, ImageFont
W,H=1080,1800
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),B); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,560],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((230,230)); im.paste(logo,(60,50),logo)
d.text((320,70),"WABƲƐ",font=B_(170),fill=G)
d.text((326,270),"MERCI À TOUS !",font=B_(58),fill=B)
d.text((62,390),"Merci à celles et ceux qui ont fêté",font=R_(40),fill=G)
d.text((62,445),"l'OVAZU, la fête du fonio, le 5 décembre",font=R_(40),fill=G)
d.rectangle([0,560,W,585],fill=G)
y=660
d.text((W//2,y),"Ovazu, c'est l'unité des peuples",font=B_(50),fill=N,anchor="mm"); y+=80
d.text((W//2,y),"Akposso et Akébou, et notre langue",font=B_(50),fill=N,anchor="mm"); y+=80
d.text((W//2,y),"qui continue de vivre.",font=B_(50),fill=N,anchor="mm"); y+=170
d.rounded_rectangle([60,y,1020,y+150],30,fill=G)
d.text((W//2,y+75),"ƆVAZƲ A BA !",font=B_(70),fill=V,anchor="mm")
y+=260
d.text((W//2,y),"Partageons, écrivons, parlons",font=R_(46),fill=N,anchor="mm"); y+=70
d.text((W//2,y),"notre langue ikposso.",font=R_(46),fill=N,anchor="mm")
d.rectangle([0,H-380,W,H],fill=V)
d.text((W//2,H-330),"ENSEMBLE, GARDONS",font=B_(54),fill=G,anchor="mm")
d.text((W//2,H-265),"NOTRE LANGUE VIVANTE !",font=B_(54),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-06/merci-ovazu.jpg',quality=92)
print("ok")
