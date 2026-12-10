from PIL import Image, ImageDraw, ImageFont
W,H=1080,1800
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,470],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((230,230)); im.paste(logo,(60,50),logo)
d.text((320,70),"WABƲƐ",font=B_(170),fill=G)
d.text((326,275),"LE MOT DU JOUR",font=B_(60),fill=B)
d.text((326,360),"Ikposso word of the day",font=R_(42),fill=G)
d.rectangle([0,470,W,495],fill=G)
d.text((W//2,610),"Bonne journée",font=B_(80),fill=M,anchor="mm")
d.text((W//2,700),"Have a good day",font=R_(46),fill=N,anchor="mm")
d.rounded_rectangle([60,780,1020,1010],40,fill=V)
d.text((W//2,895),"Ɛwʋɩ́ɛ kɔ bʋɛ o",font=B_(92),fill=G,anchor="mm")
d.text((W//2,1080),"Dis-le à quelqu'un aujourd'hui !",font=B_(46),fill=N,anchor="mm")
d.rounded_rectangle([60,1150,1020,1330],30,fill=G)
d.text((W//2,1205),"📖 411 mots ikposso en ligne".replace("📖 ",""),font=B_(50),fill=V,anchor="mm")
d.text((W//2,1280),"adomhub.github.io/WABOU-WAB-/mots/",font=B_(36),fill=V,anchor="mm")
d.rectangle([0,H-400,W,H],fill=V)
d.text((W//2,H-345),"ENSEMBLE, GARDONS",font=B_(54),fill=G,anchor="mm")
d.text((W//2,H-280),"NOTRE LANGUE VIVANTE !",font=B_(54),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-200
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-11/mot-du-jour-bonne-journee.jpg',quality=92)
print("ok")
