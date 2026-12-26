from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,250],fill=V)
    logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((190,190)); im.paste(logo,(40,30),logo)
    d.text((255,30),"WABƲƐ",font=B_(140),fill=G); d.text((262,195),"Culture Akposso",font=B_(40),fill=B)
    d.rectangle([0,250,W,268],fill=G)
    d.text((W//2,350),"PRIX DU MARCHÉ",font=B_(96),fill=V,anchor="mm")
    d.text((W//2,445),"Samedi 26 décembre 2026",font=B_(50),fill=R,anchor="mm")
    y=510
    d.rounded_rectangle([40,y,1040,y+560],34,fill=B,outline=V,width=6)
    d.text((W//2,y+80),"FONIO",font=B_(100),fill=M,anchor="mm")
    d.text((W//2,y+190),"ɔva",font=B_(96),fill=V,anchor="mm")
    d.rectangle([140,y+262,940,y+268],fill=G)
    d.text((W//2,y+340),"1 bol",font=B_(70),fill=M,anchor="mm")
    d.rounded_rectangle([110,y+400,970,y+530],30,fill=V)
    d.text((W//2,y+465),"1 500 F CFA",font=B_(96),fill=G,anchor="mm")
    y+=590
    d.rounded_rectangle([40,y,1040,y+230],28,fill=R)
    d.text((W//2,y+60),"Et chez vous ?",font=B_(62),fill=G,anchor="mm")
    d.text((W//2,y+135),"Le bol de fonio est à combien",font=B_(44),fill=B,anchor="mm")
    d.text((W//2,y+190),"dans votre marché ?",font=B_(44),fill=B,anchor="mm")
    y+=260
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=B_(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=B_(60),fill=G,anchor="mm")
    L=["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
    yy=y+215
    for l in L: d.text((W//2,yy),l,font=B_(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im, yy+20
im,h=dessiner(3000); im,_=dessiner(h); print(h)
im.save('publications/2026-12-26/prix-du-fonio.jpg',quality=92)
