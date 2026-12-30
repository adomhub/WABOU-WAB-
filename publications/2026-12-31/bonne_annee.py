from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
LIGNES=["ƖLƲ BƲ BƲƐ KA ƔƐ OO","ƖLƲ BƲ BƲƐ KA MƖ OO.","ƖWOLOWƲ KƆ DƲ DƲ MƖ OO","ƖLƲ FƖ KA MƖ OO","ƖLƲ FƖ KA ƆLƲ NƆ LƲ OOO"]
def fit(d,t,fs,maxw):
    while d.textlength(t,font=F(fs))>maxw: fs-=1
    return fs
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
    y=470
    t="ƖLƲ BƲ BƲƐ !"; d.text((W//2,y),t,font=F(fit(d,t,120,W-70)),fill=R,anchor="mm")
    y+=110
    d.text((W//2,y),"BONNE ANNÉE 2027",font=F(fit(d,"BONNE ANNÉE 2027",80,W-70)),fill=V,anchor="mm")
    y+=80
    d.rectangle([W//2-200,y,W//2+200,y+8],fill=G); y+=40
    h=len(LIGNES)*100+40
    d.rounded_rectangle([40,y,1040,y+h],30,fill=B,outline=G,width=6)
    yy=y+70
    for l in LIGNES:
        d.text((W//2,yy),l,font=F(fit(d,l,56,W-140)),fill=V,anchor="mm"); yy+=100
    y+=h+50
    d.text((W//2,y),"À toute la famille akposso,",font=F(46),fill=M,anchor="mm"); y+=62
    d.text((W//2,y),"au Togo, au Ghana et partout !",font=F(46),fill=M,anchor="mm"); y+=70
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=F(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=F(60),fill=G,anchor="mm")
    yy=y+215
    for l in ["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","Groupe : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ","Chaîne : whatsapp.com/channel/0029VbAKwfT1dAw8pG2amk3u"]:
        d.text((W//2,yy),l,font=F(fit(d,l,38,W-50)),fill=B,anchor="mm"); yy+=54
    return im,yy+20
im,h=dessiner(4000); im,_=dessiner(h); print(h); im.save('publications/2026-12-31/bonne-annee-2027.jpg',quality=92)
