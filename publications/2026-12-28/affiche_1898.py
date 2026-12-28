from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,250],fill=V)
    logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((190,190)); im.paste(logo,(40,30),logo)
    d.text((255,30),"WABƲƐ",font=B_(140),fill=G); d.text((262,195),"Notre histoire",font=B_(40),fill=B)
    d.rectangle([0,250,W,268],fill=G)
    T=lambda y,t,s,c: d.text((W//2,y),t,font=B_(s),fill=c,anchor="mm")
    T(350,"1898",130,R); T(465,"NOS ANCÊTRES",90,V); T(565,"ONT RÉSISTÉ",90,V)
    y=640
    for date,l1,l2 in [("12 juin 1898","À Agomé-Koutoukpa, des coups de feu","accueillent l'officier allemand von Doering."),
                       ("La riposte","Au moins 11 Akposso","sont tués."),
                       ("28 juin 1898","Von Doering revient","et incendie des villages.")]:
        d.rounded_rectangle([40,y,1040,y+200],26,fill=B,outline=V,width=4)
        T(y+50,date,52,R); T(y+115,l1,40,M); T(y+165,l2,40,M); y+=225
    d.rounded_rectangle([40,y+5,1040,y+205],28,fill=R)
    T(y+65,"Vos anciens racontent-ils cette histoire ?",40,G)
    T(y+120,"Koutoukpa, Ayomé et tous nos villages :",38,B)
    T(y+170,"envoyez leur récit en vocal 🎙",38,B) if False else T(y+170,"envoyez-nous leur récit en vocal !",38,B)
    y+=240
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=B_(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=B_(60),fill=G,anchor="mm")
    L=["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
    yy=y+215
    for l in L: d.text((W//2,yy),l,font=B_(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im, yy+20
im,h=dessiner(3000); im,_=dessiner(h); print(h)
im.save('publications/2026-12-28/resistance-1898.jpg',quality=92)
