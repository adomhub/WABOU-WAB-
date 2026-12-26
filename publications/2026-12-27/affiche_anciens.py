from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def micro(d,cx,cy,s,col):
    d.rounded_rectangle([cx-s*0.35,cy-s,cx+s*0.35,cy+s*0.2],int(s*0.35),fill=col)
    d.arc([cx-s*0.6,cy-s*0.6,cx+s*0.6,cy+s*0.6],0,180,fill=col,width=int(s*0.12))
    d.line([cx,cy+s*0.6,cx,cy+s*0.95],fill=col,width=int(s*0.12))
    d.line([cx-s*0.35,cy+s*0.95,cx+s*0.35,cy+s*0.95],fill=col,width=int(s*0.12))
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,250],fill=V)
    logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((190,190)); im.paste(logo,(40,30),logo)
    d.text((255,30),"WABƲƐ",font=B_(140),fill=G); d.text((262,195),"Culture Akposso",font=B_(40),fill=B)
    d.rectangle([0,250,W,268],fill=G)
    d.ellipse([W//2-95,300,W//2+95,490],fill=V); micro(d,W//2,385,70,G)
    d.text((W//2,560),"LA VOIX DE",font=B_(96),fill=V,anchor="mm")
    d.text((W//2,665),"NOS ANCIENS",font=B_(96),fill=R,anchor="mm")
    y=740
    d.rounded_rectangle([40,y,1040,y+150],26,fill=B,outline=V,width=4)
    d.text((W//2,y+50),"Cette semaine, enregistrez",font=B_(46),fill=M,anchor="mm")
    d.text((W//2,y+108),"un ancien de votre famille",font=B_(46),fill=M,anchor="mm")
    y+=175
    for t in ["un salut","un proverbe","un petit conte"]:
        d.rounded_rectangle([140,y,940,y+100],50,fill=V)
        d.text((W//2,y+50),t,font=B_(60),fill=G,anchor="mm"); y+=118
    d.text((W//2,y+30),"en ikposso, avec son accord",font=B_(46),fill=R,anchor="mm")
    y+=90
    d.rounded_rectangle([40,y,1040,y+210],28,fill=R)
    d.text((W//2,y+55),"Envoyez le vocal dans le groupe",font=B_(44),fill=B,anchor="mm")
    d.text((W//2,y+110),"avec son prénom et son village",font=B_(44),fill=B,anchor="mm")
    d.text((W//2,y+170),"Gardé dans WABƲƐ pour nos enfants",font=B_(40),fill=G,anchor="mm")
    y+=240
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=B_(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=B_(60),fill=G,anchor="mm")
    L=["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
    yy=y+215
    for l in L: d.text((W//2,yy),l,font=B_(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im, yy+20
im,h=dessiner(3000); im,_=dessiner(h); print(h)
im.save('publications/2026-12-27/la-voix-de-nos-anciens.jpg',quality=92)
