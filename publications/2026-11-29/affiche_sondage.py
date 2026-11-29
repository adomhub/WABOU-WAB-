from PIL import Image, ImageDraw, ImageFont
W,H=1080,1540
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); R=(0x1e,0x6b,0x3c)
Bf=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
im=Image.new('RGB',(W,H),V); d=ImageDraw.Draw(im)
logo=Image.open('publications/logo-wabue-w.png').resize((170,170)); im.paste(logo,(60,45),logo)
d.text((260,70),"WABƲƐ",font=Bf(110),fill=G)
d.text((W//2,290),"SONDAGE D'OVAZU",font=Bf(72),fill=B,anchor="mm")
d.text((W//2,390),"QUELLE COULEUR EST BONNE",font=Bf(56),fill=G,anchor="mm")
d.text((W//2,460),"POUR LES AKPOSSO ?",font=Bf(56),fill=G,anchor="mm")
y=540
opts=[("1","LE VERT DE NOS MONTAGNES",V,B),("2","L'OR DU FONIO",G,V),("3","LES DEUX ENSEMBLE",None,B),("4","UNE AUTRE COULEUR",R,B)]
for n,t,c,tc in opts:
    if c is None:
        d.rounded_rectangle([80,y,W-80,y+105],28,fill=V,outline=G,width=6)
        d.rounded_rectangle([80,y,170,y+105],28,fill=G)
    else:
        d.rounded_rectangle([80,y,W-80,y+105],28,fill=c,outline=B if c==V else c,width=4)
    d.text((125,y+52),n,font=Bf(52),fill=V if c in (G,None) else tc,anchor="mm")
    d.text((200,y+52),t,font=Bf(46),fill=tc,anchor="lm")
    y+=130
d.text((W//2,y+15),"VOTE ICI :",font=Bf(44),fill=B,anchor="mm")
d.text((W//2,y+70),"adomhub.github.io/WABOU-WAB-/#sondage",font=Bf(40),fill=G,anchor="mm")
d.rectangle([0,H-330,W,H],fill=(0x0e,0x3d,0x21))
d.text((W//2,H-275),"ENSEMBLE, GARDONS",font=Bf(54),fill=G,anchor="mm")
d.text((W//2,H-210),"NOTRE LANGUE VIVANTE !",font=Bf(54),fill=G,anchor="mm")
yy=H-140
for l in ["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]:
    d.text((W//2,yy),l,font=Bf(28),fill=B,anchor="mm"); yy+=36
im.save('publications/2026-11-29/sondage-couleur.jpg',quality=92)
print(y)
