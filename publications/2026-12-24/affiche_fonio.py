from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
mots=[("Fonio (grain cru)","ɔva"),("Fonio déjà pilé","ʋvalɩ"),("Fonio déjà préparé","aɣɛ")]
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,250],fill=V)
    logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((190,190)); im.paste(logo,(40,30),logo)
    d.text((255,30),"WABƲƐ",font=B_(140),fill=G); d.text((262,195),"Culture Akposso",font=B_(40),fill=B)
    d.rectangle([0,250,W,268],fill=G)
    d.text((W//2,345),"LE FONIO",font=B_(110),fill=V,anchor="mm")
    d.text((W//2,445),"notre plat de fête",font=B_(56),fill=R,anchor="mm")
    y=510
    for fr,ak in mots:
        d.rounded_rectangle([40,y,1040,y+170],26,fill=B,outline=V,width=4)
        d.text((W//2,y+48),fr,font=B_(46),fill=M,anchor="mm")
        d.text((W//2,y+118),ak,font=B_(76),fill=V,anchor="mm")
        y+=186
    y+=10
    d.rounded_rectangle([40,y,1040,y+200],28,fill=V)
    d.text((W//2,y+50),"En 1898, un Allemand notait",font=B_(42),fill=B,anchor="mm")
    d.text((W//2,y+105),"déjà le mot « ovai »",font=B_(42),fill=B,anchor="mm")
    d.text((W//2,y+160),"pour le fonio akposso !",font=B_(42),fill=G,anchor="mm")
    y+=225
    d.rounded_rectangle([40,y,1040,y+250],28,fill=R)
    d.text((W//2,y+50),"Joyeux Noël !",font=B_(60),fill=G,anchor="mm")
    d.text((W//2,y+125),"Ɩlʋ bʋɛ kaɣɛ,",font=B_(56),fill=B,anchor="mm")
    d.text((W//2,y+195),"ɩlʋ bʋ bʋɛ kɛ oo",font=B_(56),fill=B,anchor="mm")
    y+=270
    d.text((W//2,y+20),"Carte de vœux : site WABƲƐ → #cartes",font=B_(38),fill=V,anchor="mm")
    y+=70
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=B_(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=B_(60),fill=G,anchor="mm")
    L=["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
    yy=y+215
    for l in L: d.text((W//2,yy),l,font=B_(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im, yy+20
im,h=dessiner(3000); im,_=dessiner(h); print(h)
im.save('publications/2026-12-24/le-fonio.jpg',quality=92)
