from PIL import Image, ImageDraw, ImageFont
W,H=1080,1990
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,470],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((230,230)); im.paste(logo,(60,50),logo)
d.text((320,70),"WABƲƐ",font=B_(170),fill=G)
d.text((326,275),"PARLONS IKPOSSO",font=B_(58),fill=B)
d.text((326,360),"Let's speak Ikposso",font=R_(42),fill=G)
d.rectangle([0,470,W,495],fill=G)
y=560
for fr,ak,en in [("Comment tu t'appelles ?","Azɔɣɛ nʋmɛ ?","What is your name?"),("Je m'appelle WABƲƐ","Azɔnɔ nʋ WABƲƐ","My name is WABƲƐ")]:
    d.text((W//2,y+30),fr,font=B_(64),fill=M,anchor="mm")
    d.rounded_rectangle([60,y+90,1020,y+280],40,fill=V)
    d.text((W//2,y+185),ak,font=B_(90),fill=G,anchor="mm")
    d.text((W//2,y+330),en,font=R_(42),fill=N,anchor="mm")
    y+=410
d.rounded_rectangle([60,y,1020,y+180],30,fill=G)
d.text((W//2,y+55),"Et toi, comment tu t'appelles ?",font=B_(46),fill=V,anchor="mm")
d.text((W//2,y+125),"Réponds en ikposso, en vocal !",font=B_(46),fill=V,anchor="mm")
print(y+180,H-400)
d.rectangle([0,H-400,W,H],fill=V)
d.text((W//2,H-345),"ENSEMBLE, GARDONS",font=B_(54),fill=G,anchor="mm")
d.text((W//2,H-280),"NOTRE LANGUE VIVANTE !",font=B_(54),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-200
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-20/comment-tu-t-appelles.jpg',quality=92)
