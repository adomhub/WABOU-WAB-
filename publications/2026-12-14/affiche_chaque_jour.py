from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,330],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((200,200)); im.paste(logo,(60,60),logo)
d.text((290,60),"WABƲƐ",font=B_(150),fill=G)
d.text((298,245),"Culture Akposso · Togo & Ghana",font=R_(38),fill=B)
d.rectangle([0,330,W,350],fill=G)
d.text((W//2,425),"☀️ CHAQUE JOUR".replace("☀️ ",""),font=B_(70),fill=V,anchor="mm")
d.text((W//2,505),"un mot ikposso et sa vraie prononciation",font=B_(40),fill=M,anchor="mm")
d.text((W//2,565),"Every day: an Ikposso word and how to say it",font=R_(34),fill=N,anchor="mm")
cap=Image.open('publications/2026-12-14/capture-accueil.png').crop((0,0,780,1060))
cw=640; ch=int(cap.height*cw/cap.width); cap=cap.resize((cw,ch),Image.LANCZOS)
x0=(W-cw)//2; y0=620
d.rounded_rectangle([x0-18,y0-18,x0+cw+18,y0+ch+18],40,fill=N)
mask=Image.new('L',(cw,ch),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,cw,ch],26,fill=255); im.paste(cap,(x0,y0),mask)
y=y0+ch+45
d.text((W//2,y),"▶ Écoute · 🔍 Cherche · Reviens demain !".replace(" 🔍",""),font=B_(40),fill=V,anchor="mm")
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-14/chaque-jour-un-mot-ikposso.jpg',quality=92); print(y)
