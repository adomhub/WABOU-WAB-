from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
    d.text((W//2,445),"MINI-QUIZ",font=F(110),fill=V,anchor="mm")
    d.text((W//2,545),"du mercredi · Au champ",font=F(52),fill=R,anchor="mm")
    y=610
    d.rounded_rectangle([40,y,1040,y+330],34,fill=V)
    d.text((W//2,y+75),"Que veut dire",font=F(56),fill=B,anchor="mm")
    d.text((W//2,y+185),"« ɛvi ɣɛ »",font=F(120),fill=G,anchor="mm")
    d.text((W//2,y+285),"?",font=F(70),fill=B,anchor="mm")
    y+=370
    for l,t in (("A","La houe"),("B","Le coupe-coupe"),("C","Le bord du champ")):
        d.rounded_rectangle([60,y,1020,y+120],60,fill=B,outline=V,width=5)
        d.ellipse([78,y+12,174,y+108],fill=G); d.text((126,y+60),l,font=F(62),fill=V,anchor="mm")
        d.text((205,y+60),t,font=F(64),fill=M,anchor="lm"); y+=142
    y+=10
    d.text((W//2,y+30),"Répondez A, B ou C en commentaire !",font=F(44),fill=R,anchor="mm")
    d.text((W//2,y+92),"La réponse ce soir dans le groupe WhatsApp",font=F(36),fill=M,anchor="mm")
    y+=150
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=F(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=F(60),fill=G,anchor="mm")
    yy=y+215
    for l in ["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]:
        d.text((W//2,yy),l,font=F(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im,yy+20
im,h=dessiner(4000); im,_=dessiner(h); im.save('publications/2026-12-30/quiz-au-champ.jpg',quality=92); print(h)
