from PIL import Image, ImageDraw, ImageFont
W,H=1080,1800
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),B); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,520],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((230,230)); im.paste(logo,(60,50),logo)
d.text((320,70),"WABƲƐ",font=B_(170),fill=G)
d.text((326,270),"ÉCRIS, IL TE RÉPOND",font=B_(52),fill=B)
d.text((62,380),"Écris un mot ou une phrase ikposso :",font=R_(40),fill=G)
d.text((62,435),"WABƲƐ te donne le sens, avec la voix.",font=R_(40),fill=G)
d.rectangle([0,520,W,545],fill=G)
def bulle(y,txt,moi):
    f=B_(46); w=d.textlength(txt,font=f)+70
    x0= W-60-w if moi else 60
    d.rounded_rectangle([x0,y,x0+w,y+100],40,fill=(V if moi else C))
    d.text((x0+35,y+50),txt,font=f,fill=(B if moi else N),anchor="lm")
y=600
bulle(y,"azɔɣɛ nʋmɛ ?",True); y+=130
bulle(y,"▶  = Comment t'appelles-tu ?",False); y+=160
bulle(y,"ɩvʋao",True); y+=130
bulle(y,"▶  = Bonjour",False); y+=190
d.rounded_rectangle([60,y,1020,y+190],30,fill=G)
d.text((W//2,y+62),"Même SANS internet",font=B_(54),fill=V,anchor="mm")
d.text((W//2,y+135),"après une première visite",font=R_(40),fill=V,anchor="mm")
y+=250
d.text((W//2,y),"Essaie avec ton mot préféré !",font=B_(46),fill=N,anchor="mm")
d.rectangle([0,H-380,W,H],fill=V)
d.text((W//2,H-330),"ENSEMBLE, GARDONS",font=B_(54),fill=G,anchor="mm")
d.text((W//2,H-265),"NOTRE LANGUE VIVANTE !",font=B_(54),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-08/chat-wabue.jpg',quality=92)
print("ok")
