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
d.text((W//2,345),"LA VRAIE RICHESSE",font=B_(70),fill=V,anchor="mm")
d.text((W//2,425),"DU PEUPLE AKPOSSO",font=B_(70),fill=V,anchor="mm")
items=["Notre langue","Nos savoirs","Notre terre","Notre entraide","Nos fêtes et nos contes"]
y=500
for t in items:
    d.rounded_rectangle([110,y,970,y+96],24,fill=B,outline=V,width=4)
    d.text((W//2,y+48),t,font=B_(54),fill=V,anchor="mm")
    y+=112
y+=20
d.text((W//2,y+20),"Un peuple ne perd sa richesse",font=B_(48),fill=M,anchor="mm")
d.text((W//2,y+80),"que s'il cesse de la transmettre.",font=B_(48),fill=M,anchor="mm")
y+=140
d.rounded_rectangle([60,y,1020,y+250],30,fill=V)
d.text((W//2,y+65),"Écoutons nos anciens.",font=B_(52),fill=G,anchor="mm")
d.text((W//2,y+130),"Parlons ikposso",font=B_(52),fill=B,anchor="mm")
d.text((W//2,y+192),"à nos enfants !",font=B_(52),fill=B,anchor="mm")
print(y+250)
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-18/la-vraie-richesse.jpg',quality=92)
