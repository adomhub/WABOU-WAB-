from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,250],fill=V)
    logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((190,190)); im.paste(logo,(40,30),logo)
    d.text((255,30),"WABƲƐ",font=B_(140),fill=G); d.text((262,195),"Culture Akposso",font=B_(40),fill=B)
    d.rectangle([0,250,W,268],fill=G)
    d.text((W//2,330),"NOUVEAU !",font=B_(64),fill=R,anchor="mm")
    d.text((W//2,420),"LIS UNE PHRASE",font=B_(92),fill=V,anchor="mm")
    d.text((W//2,510),"EN IKPOSSO",font=B_(92),fill=V,anchor="mm")
    y=570
    d.rounded_rectangle([60,y,1020,y+230],30,fill=B,outline=G,width=6)
    d.text((W//2,y+50),"Exemple sur le site :",font=B_(36),fill=M,anchor="mm")
    d.text((W//2,y+125),"ɔlɔ nʋ wlʋ",font=B_(80),fill=V,anchor="mm")
    d.text((W//2,y+192),"Penser",font=B_(42),fill=N,anchor="mm")
    y+=260
    steps=[("Ouvre le site WABƲƐ",None),("Accueil, « Voix akposso » :","« Je lis une phrase »"),("Appuie sur le micro","et lis à voix haute"),("Envoie, puis la suivante !","rien à écrire")]
    for i,(t1,t2) in enumerate(steps,1):
        h=130 if t2 else 100
        d.rounded_rectangle([40,y,1040,y+h],24,fill=B,outline=V,width=4)
        d.ellipse([60,y+h//2-42,144,y+h//2+42],fill=G); d.text((102,y+h//2),str(i),font=B_(52),fill=V,anchor="mm")
        if t2:
            d.text((170,y+16),t1,font=B_(46),fill=V); d.text((170,y+74),t2,font=B_(38),fill=M)
        else:
            d.text((170,y+h//2),t1,font=B_(46),fill=V,anchor="lm")
        y+=h+14
    y+=6
    d.rounded_rectangle([40,y,1040,y+180],28,fill=R)
    d.text((W//2,y+50),"Ta voix apprend au téléphone",font=B_(46),fill=B,anchor="mm")
    d.text((W//2,y+112),"à comprendre l'ikposso !",font=B_(46),fill=B,anchor="mm")
    d.text((W//2,y+158),"Alexi écoute chaque voix",font=B_(32),fill=G,anchor="mm")
    y+=210
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=B_(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=B_(60),fill=G,anchor="mm")
    L=["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
    yy=y+215
    for l in L: d.text((W//2,yy),l,font=B_(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im, yy+20
im,h=dessiner(3000); im,_=dessiner(h); print(h)
im.save('publications/2026-12-24/lis-une-phrase.jpg',quality=92)
