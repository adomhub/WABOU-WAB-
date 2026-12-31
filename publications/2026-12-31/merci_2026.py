from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
ITEMS=["Le site WABƲƐ, gratuit pour tous","Le dictionnaire : plus de 480 mots ikposso","La banque de voix ikposso","Le clavier ikposso sur Android","Les stickers et le calendrier akposso","L'ikposso accepté par Mozilla Common Voice","L'accord de l'Université du Ghana","Le prix du marché chaque semaine","L'annuaire des artisans et les partenaires","Le groupe et la chaîne WhatsApp"]
def fit(d,t,fs,maxw):
    while d.textlength(t,font=F(fs))>maxw: fs-=1
    return fs
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
    d.text((W//2,450),"MERCI POUR 2026 !",font=F(fit(d,"MERCI POUR 2026 !",96,W-70)),fill=R,anchor="mm")
    d.text((W//2,540),"Ensemble, nous avons construit :",font=F(fit(d,"Ensemble, nous avons construit :",50,W-70)),fill=M,anchor="mm")
    y=600
    for t in ITEMS:
        d.rounded_rectangle([50,y,1030,y+92],46,fill=B,outline=V,width=4)
        d.ellipse([72,y+22,120,y+70],fill=G); d.text((96,y+46),"✓",font=F(34),fill=V,anchor="mm")
        d.text((140,y+46),t,font=F(fit(d,t,42,860)),fill=V,anchor="lm"); y+=106
    y+=20
    d.text((W//2,y+20),"Merci à chacun de vous 🙏".replace(" 🙏",""),font=F(56),fill=V,anchor="mm"); y+=85
    d.text((W//2,y),"En 2027, enregistrons nos anciens !",font=F(fit(d,"En 2027, enregistrons nos anciens !",48,W-70)),fill=R,anchor="mm"); y+=70
    t="ƖLƲ BƲ BƲƐ KA MƖ OO"; d.text((W//2,y),t,font=F(fit(d,t,70,W-70)),fill=V,anchor="mm"); y+=80
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=F(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=F(60),fill=G,anchor="mm")
    yy=y+215
    for l in ["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","Groupe : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ","Chaîne : whatsapp.com/channel/0029VbAKwfT1dAw8pG2amk3u"]:
        d.text((W//2,yy),l,font=F(fit(d,l,38,W-50)),fill=B,anchor="mm"); yy+=54
    return im,yy+20
im,h=dessiner(4000); im,_=dessiner(h); print(h); im.save('publications/2026-12-31/merci-pour-2026.jpg',quality=92)
