from PIL import Image, ImageDraw, ImageFont
W=1080
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
def tete(im,d):
    d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
def pied(d,y,H):
    d.rectangle([0,y,W,H],fill=V)
    d.text((W//2,y+60),"ENSEMBLE, GARDONS",font=F(60),fill=G,anchor="mm")
    d.text((W//2,y+135),"NOTRE LANGUE VIVANTE !",font=F(60),fill=G,anchor="mm")
    yy=y+215
    for l in ["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]:
        d.text((W//2,yy),l,font=F(38 if len(l)<35 else 34),fill=B,anchor="mm"); yy+=54
    return yy+20
def puces(d,y,mots):
    x0,x=50,50; h=84
    rows=[[]];wsum=60
    for m in mots:
        w=d.textlength(m,font=F(42))+56
        if wsum+w>W-40: rows.append([]); wsum=60
        rows[-1].append((m,w)); wsum+=w+16
    for row in rows:
        tot=sum(w for _,w in row)+16*(len(row)-1); x=(W-tot)//2
        for m,w in row:
            d.rounded_rectangle([x,y,x+w,y+h-14],35,fill=B,outline=V,width=4)
            d.text((x+w/2,y+(h-14)/2),m,font=F(42),fill=V,anchor="mm"); x+=w+16
        y+=h
    return y
def etapes(d,y,L):
    d.text((W//2,y+30),"Comment s'inscrire ?",font=F(56),fill=R,anchor="mm"); y+=80
    for i,t in enumerate(L,1):
        lines=t.split('\n'); hh=40+56*len(lines)
        d.rounded_rectangle([40,y,1040,y+hh],26,fill=B,outline=V,width=4)
        d.ellipse([60,y+hh/2-38,136,y+hh/2+38],fill=V); d.text((98,y+hh/2),str(i),font=F(50),fill=G,anchor="mm")
        for j,l in enumerate(lines): d.text((160,y+20+56*j),l,font=F(42),fill=M)
        y+=hh+16
    return y
def affiche(nom,titre1,titre2,sous,mots,steps,note):
    def dessiner(H):
        im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im); tete(im,d)
        for yy,t in ((440,titre1),(530,titre2)):
            fs=76
            while d.textlength(t,font=F(fs))>W-70: fs-=2
            d.text((W//2,yy),t,font=F(fs),fill=V,anchor="mm")
        y=590
        for l in sous:
            d.text((W//2,y+30),l,font=F(48),fill=R,anchor="mm"); y+=64
        y=puces(d,y+20,mots)+10
        y=etapes(d,y,steps)
        d.text((W//2,y+30),note,font=F(38),fill=M,anchor="mm")
        return im,pied(d,y+80,H)
    im,h=dessiner(4000); im,_=dessiner(h); im.save(f'publications/2026-12-29/{nom}.jpg',quality=92); print(nom,h)
affiche('artisans-de-chez-nous',"ARTISANS,","COMMERÇANTS, SERVICES",["Votre place GRATUITE","dans l'Annuaire de WABƲƐ"],
 ["Couturière","Menuisier","Maçon","Électricien","Coiffeur","Mécanicien","Soudeur","Vendeuse de fonio"],
 ["Ouvrez WABƲƐ, menu ☰\n→ « Annuaire local »","Touchez « Figurer ici »","Envoyez : nom, métier, village,\nnuméro + photo de votre travail"],
 "Alexi vérifie avant d'afficher votre fiche.")
affiche('partenaires-wabue',"COMMERCES, ARTISTES,","ÉVÉNEMENTS",["Faites connaître votre activité","à toute la communauté akposso"],
 ["Boutique","Restaurant","Maquis","Artiste","Concert","Fête","Hôtel","Transport"],
 ["Ouvrez WABƲƐ, menu ☰\n→ « Partenaires »","Touchez « Faire apparaître\nmon activité ici »","Envoyez : nom, type, ville,\nnuméro + photo ou vidéo"],
 "Togo · Ghana · Diaspora")
