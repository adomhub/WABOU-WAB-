from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23); WA=(0x07,0x5E,0x54)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
    d.text((W//2,445),"NOUVEAU !",font=F(80),fill=R,anchor="mm")
    d.text((W//2,540),"La chaîne WhatsApp",font=F(72),fill=V,anchor="mm")
    d.text((W//2,625),"de WABƲƐ",font=F(72),fill=V,anchor="mm")
    y=690
    d.rounded_rectangle([40,y,1040,y+120],30,fill=WA)
    d.text((W//2,y+60),"Suivez-la en un geste",font=F(58),fill=B,anchor="mm")
    y+=150
    d.text((W//2,y+20),"Chaque jour, recevez :",font=F(50),fill=M,anchor="mm"); y+=70
    for t in ("l'affiche du jour","le mot ikposso du jour","les proverbes et les contes","les prix du marché"):
        d.rounded_rectangle([110,y,970,y+92],46,fill=B,outline=V,width=4)
        d.text((W//2,y+46),t,font=F(48),fill=V,anchor="mm"); y+=108
    y+=10
    d.rounded_rectangle([40,y,1040,y+250],28,fill=B,outline=G,width=5)
    d.text((W//2,y+50),"Comment suivre ?",font=F(50),fill=R,anchor="mm")
    d.text((W//2,y+120),"Touchez le lien de la chaîne,",font=F(42),fill=M,anchor="mm")
    d.text((W//2,y+178),"puis « Suivre ».",font=F(42),fill=M,anchor="mm")
    d.text((W//2,y+225),"C'est gratuit, votre numéro reste caché.",font=F(32),fill=M,anchor="mm")
    y+=290
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=F(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=F(60),fill=G,anchor="mm")
    yy=y+215
    for l in ["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","Groupe : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ","Chaîne : whatsapp.com/channel/0029VbAKwfT1dAw8pG2amk3u"]:
        fs=38
        while d.textlength(l,font=F(fs))>W-50: fs-=1
        d.text((W//2,yy),l,font=F(fs),fill=G if l.startswith('Chaîne') else B,anchor="mm"); yy+=54
    return im,yy+20
im,h=dessiner(4000); im,_=dessiner(h); print(h); im.save('publications/2026-12-30/chaine-whatsapp-wabue.jpg',quality=92)
