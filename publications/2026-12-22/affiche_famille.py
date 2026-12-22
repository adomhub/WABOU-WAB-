from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
mots=[("Père","ɩ́lá"),("Mère","ɩ́nà"),("Frère","ɩ́vla"),("Sœur","ɩ́nedza"),("Grand-père","alévlé"),("Grand-mère","ɩ́névlé"),("Enfant","évɩdzé"),("Mari","ɔnyɩ")]
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,250],fill=V)
    logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((190,190)); im.paste(logo,(40,30),logo)
    d.text((255,30),"WABƲƐ",font=B_(140),fill=G); d.text((262,195),"Culture Akposso",font=B_(40),fill=B)
    d.rectangle([0,250,W,268],fill=G)
    d.text((W//2,340),"LA FAMILLE",font=B_(100),fill=V,anchor="mm")
    d.rounded_rectangle([290,400,790,520],30,fill=V)
    d.text((W//2,460),"ʋlʋ̀",font=B_(90),fill=G,anchor="mm")
    d.text((W//2,570),"Semaine de Noël · mardi",font=B_(40),fill=R,anchor="mm")
    y=620
    for fr,ak in mots:
        d.rounded_rectangle([40,y,1040,y+118],24,fill=B,outline=V,width=4)
        d.text((80,y+59),fr,font=B_(52),fill=M,anchor="lm")
        d.text((1000,y+59),ak,font=B_(64),fill=V,anchor="rm")
        y+=132
    y+=10
    d.rounded_rectangle([40,y,1040,y+180],28,fill=R)
    d.text((W//2,y+50),"Et chez toi, au village ?",font=B_(50),fill=B,anchor="mm")
    d.text((W//2,y+112),"Dis-nous en vocal comment",font=B_(40),fill=B,anchor="mm")
    d.text((W//2,y+155),"on dit ces mots chez toi !",font=B_(40),fill=G,anchor="mm")
    y+=210
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=B_(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=B_(60),fill=G,anchor="mm")
    L=["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
    yy=y+215
    for l in L: d.text((W//2,yy),l,font=B_(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im, yy+20
im,h=dessiner(3000); im,_=dessiner(h); print(h)
im.save('publications/2026-12-22/la-famille.jpg',quality=92)
