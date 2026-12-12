from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,400],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((220,220)); im.paste(logo,(60,50),logo)
d.text((310,60),"WABƲƐ",font=B_(165),fill=G)
d.rounded_rectangle([316,270,640,350],20,fill=G); d.text((478,310),"NOUVEAU !",font=B_(48),fill=V,anchor="mm")
d.text((665,310),"New!",font=B_(44),fill=G,anchor="lm")
d.rectangle([0,400,W,422],fill=G)
d.text((W//2,500),"Propose un mot ikposso",font=B_(64),fill=M,anchor="mm")
d.text((W//2,585),"AVEC TA VOIX 🎤".replace(" 🎤",""),font=B_(78),fill=V,anchor="mm")
d.text((W//2,655),"Suggest an Ikposso word with your voice",font=R_(36),fill=N,anchor="mm")
# capture
cap=Image.open('publications/2026-12-12/capture-formulaire.png').crop((0,398,720,1530))
cw=470; ch=int(cap.height*cw/cap.width); cap=cap.resize((cw,ch),Image.LANCZOS)
x0,y0=570,720
d.rounded_rectangle([x0-16,y0-16,x0+cw+16,y0+ch+16],36,fill=N)
mask=Image.new('L',(cw,ch),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,cw,ch],24,fill=255); im.paste(cap,(x0,y0),mask)
# étapes
steps=[("1","Écris le mot","en ikposso"),("2","Donne son sens","en français"),("3","Dis-le à voix","haute 🎤".replace(" 🎤","")),("4","Envoie !","Alexi vérifie")]
y=740
for n,a,b in steps:
    d.ellipse([50,y,130,y+80],fill=V); d.text((90,y+40),n,font=B_(48),fill=G,anchor="mm")
    d.text((148,y+8),a,font=B_(38),fill=N); d.text((148,y+52),b,font=R_(34),fill=M)
    y+=160
d.text((50,y-20),"Ta voix entre",font=B_(34),fill=V); d.text((50,y+22),"dans le dictionnaire",font=B_(34),fill=V)
d.rectangle([0,H-400,W,H],fill=V)
d.text((W//2,H-345),"ENSEMBLE, GARDONS",font=B_(54),fill=G,anchor="mm")
d.text((W//2,H-280),"NOTRE LANGUE VIVANTE !",font=B_(54),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-200
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-12/nouveau-proposer-un-mot-avec-ta-voix.jpg',quality=92)
print(y0+ch)
