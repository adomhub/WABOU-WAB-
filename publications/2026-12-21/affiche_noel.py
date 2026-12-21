from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
jours=[("LUNDI","Salut de Noël","aussi en vocal sur le site"),
("MARDI","La famille",None),("MERCREDI","Mini-quiz",None),
("JEUDI","Plat de fête : fonio",None),("VENDREDI","Joyeux Noël !","proverbe en vocal"),
("SAMEDI","Prix du marché",None),("DIMANCHE","Merci !","vous choisissez le sujet")]
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,250],fill=V)
    logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((190,190)); im.paste(logo,(40,30),logo)
    d.text((255,30),"WABƲƐ",font=B_(140),fill=G); d.text((262,195),"Culture Akposso",font=B_(40),fill=B)
    d.rectangle([0,250,W,268],fill=G)
    d.text((W//2,345),"SEMAINE",font=B_(100),fill=R,anchor="mm")
    d.text((W//2,455),"DE NOËL",font=B_(100),fill=R,anchor="mm")
    d.text((W//2,545),"du 21 au 27 décembre",font=B_(52),fill=V,anchor="mm")
    y=600
    for j,t,s in jours:
        h=150 if s else 112
        noel = j=="VENDREDI"
        d.rounded_rectangle([30,y,1050,y+h],24,fill=(R if noel else B),outline=V,width=4)
        d.rounded_rectangle([30,y,360,y+h],24,fill=(G if noel else V))
        d.text((195,y+h//2),j,font=B_(46),fill=(R if noel else G),anchor="mm")
        tc = B if noel else V
        if s:
            d.text((385,y+18),t,font=B_(54),fill=tc); d.text((385,y+88),s,font=B_(36),fill=(G if noel else M))
        else:
            d.text((385,y+h//2),t,font=B_(54),fill=tc,anchor="lm")
        y+=h+14
    y+=10
    d.rounded_rectangle([30,y,1050,y+190],28,fill=R)
    d.text((W//2,y+50),"CARTE DE VŒUX",font=B_(58),fill=B,anchor="mm")
    d.text((W//2,y+110),"en ikposso, à offrir !",font=B_(46),fill=B,anchor="mm")
    d.text((W//2,y+160),"site WABƲƐ → #cartes",font=B_(40),fill=G,anchor="mm")
    y+=220
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=B_(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=B_(60),fill=G,anchor="mm")
    L=["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
    yy=y+215
    for l in L: d.text((W//2,yy),l,font=B_(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im, yy+20
im,h=dessiner(3000); im,_=dessiner(h); print(h)
im.save('publications/2026-12-21/semaine-de-noel.jpg',quality=92)
