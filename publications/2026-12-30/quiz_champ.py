from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
    d.text((W//2,440),"MINI-QUIZ DU MERCREDI",font=F(66),fill=R,anchor="mm")
    d.text((W//2,515),"Au champ  ·  ʋsɩ",font=F(52),fill=M,anchor="mm")
    y=570
    d.rounded_rectangle([40,y,1040,y+250],30,fill=V)
    d.text((W//2,y+70),"Que veut dire",font=F(56),fill=B,anchor="mm")
    d.text((W//2,y+165),"« ɛvlɩ ɣɛ » ?",font=F(104),fill=G,anchor="mm")
    y+=285
    for l,t in (("A","La houe"),("B","Le coupe-coupe"),("C","Le panier")):
        d.rounded_rectangle([90,y,990,y+110],55,fill=B,outline=V,width=5)
        d.ellipse([110,y+12,196,y+98],fill=V); d.text((153,y+55),l,font=F(56),fill=G,anchor="mm")
        d.text((230,y+55),t,font=F(60),fill=M,anchor="lm"); y+=130
    d.text((W//2,y+35),"Répondez A, B ou C en commentaire !",font=F(44),fill=R,anchor="mm")
    y+=100
    d.rounded_rectangle([40,y,1040,y+300],28,fill=B,outline=G,width=5)
    d.text((W//2,y+50),"Apprenez aussi :",font=F(46),fill=V,anchor="mm")
    yy=y+110
    for ak,fr in (("ʋsɩ","le champ"),("ʋsɩ nʋ","le bord du champ"),("ʋsɩ lɩ aɣɛtʋ","à côté du champ")):
        d.text((W//2,yy),f"{ak}  =  {fr}",font=F(44),fill=M,anchor="mm"); yy+=62
    y+=330
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=F(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=F(60),fill=G,anchor="mm")
    yy=y+215
    for l in ["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]:
        d.text((W//2,yy),l,font=F(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im,yy+20
im,h=dessiner(4000); im,_=dessiner(h); print(h); im.save('publications/2026-12-30/quiz-au-champ.jpg',quality=92)
