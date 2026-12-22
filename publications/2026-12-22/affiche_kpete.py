from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def dessiner(H):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,250],fill=V)
    logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((190,190)); im.paste(logo,(40,30),logo)
    d.text((255,30),"WABƲƐ",font=B_(140),fill=G); d.text((262,195),"Culture Akposso",font=B_(40),fill=B)
    d.rectangle([0,250,W,268],fill=G)
    d.text((W//2,340),"NOS ANCIENS",font=B_(84),fill=V,anchor="mm")
    d.text((W//2,430),"SE SOUVIENNENT-ILS",font=B_(70),fill=V,anchor="mm")
    d.text((W//2,515),"DE KPÉTÈ-MAFLO ?",font=B_(80),fill=R,anchor="mm")
    y=580
    d.rounded_rectangle([40,y,1040,y+330],28,fill=V)
    lignes=["Février 1896 :","des guerriers akposso","arrêtent une colonne allemande","et libèrent les porteurs","en une journée de combat."]
    yy=y+45
    for i,l in enumerate(lignes):
        d.text((W//2,yy),l,font=B_(50 if i==0 else 44),fill=(G if i==0 else B),anchor="mm"); yy+=62
    y+=350
    d.text((W//2,y+25),"Source : historien K.-O. Bassa (2006)",font=B_(32),fill=M,anchor="mm")
    y+=75
    d.text((W//2,y+20),"Ce que les livres ne disent pas :",font=B_(46),fill=V,anchor="mm")
    y+=60
    qs=["Qui menait les guerriers ?","Combien de porteurs libérés ?","Où sont-ils allés ensuite ?","Que racontent nos anciens ?"]
    for i,q in enumerate(qs,1):
        d.rounded_rectangle([40,y,1040,y+110],24,fill=B,outline=V,width=4)
        d.ellipse([60,y+15,140,y+95],fill=G); d.text((100,y+55),str(i),font=B_(50),fill=V,anchor="mm")
        d.text((165,y+55),q,font=B_(48),fill=V,anchor="lm")
        y+=124
    y+=6
    d.rounded_rectangle([40,y,1040,y+150],28,fill=R)
    d.text((W//2,y+48),"Demande à un ancien",font=B_(52),fill=B,anchor="mm")
    d.text((W//2,y+110),"et envoie son récit en vocal !",font=B_(44),fill=G,anchor="mm")
    y+=180
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=B_(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=B_(60),fill=G,anchor="mm")
    L=["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
    yy=y+215
    for l in L: d.text((W//2,yy),l,font=B_(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return im, yy+20
im,h=dessiner(3000); im,_=dessiner(h); print(h)
im.save('publications/2026-12-22/kpete-maflo-1896.jpg',quality=92)
