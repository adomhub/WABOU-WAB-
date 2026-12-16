from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,250],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((170,170)); im.paste(logo,(50,40),logo)
d.text((250,45),"WABƲƐ",font=B_(120),fill=G)
d.text((256,190),"Culture Akposso · Togo & Ghana",font=R_(34),fill=B)
d.rectangle([0,250,W,266],fill=G)
d.text((W//2,330),"QUAND UNE LANGUE MEURT,",font=B_(54),fill=V,anchor="mm")
d.text((W//2,395),"QU'EST-CE QU'ON PERD ?",font=B_(54),fill=M,anchor="mm")
d.text((W//2,455),"Notre ikposso porte tout le savoir de nos ancêtres",font=R_(32),fill=N,anchor="mm")
items=[("Médecine des anciens","plantes, feuilles, racines"),("Le savoir de la terre","semer, pluie, saisons"),
("Les proverbes","la sagesse de nos pères"),("Les contes","les veillées des enfants"),
("Notre histoire","familles, villages, clans"),("Les noms et la famille","sens des prénoms, parenté"),
("Les règles et valeurs","respect, accueil, interdits"),("Fêtes, chants, danses","joie, deuil, récoltes"),
("La spiritualité","prières, bénédictions"),("Les métiers","tissage, poterie, forge"),
("La cuisine","nos plats et leurs noms"),("L'humour","expressions et jeux de mots")]
x0s=[45,550]; y=505; rh=148
for i,(t,s) in enumerate(items):
    col=i%2; row=i//2; x=x0s[col]; yy=y+row*rh
    d.rounded_rectangle([x,yy,x+485,yy+128],22,fill=B,outline=V,width=3)
    d.ellipse([x+16,yy+29,x+86,yy+99],fill=V); d.text((x+51,yy+64),str(i+1),font=B_(36),fill=G,anchor="mm")
    d.text((x+102,yy+30),t,font=B_(29),fill=V); d.text((x+102,yy+76),s,font=R_(25),fill=M)
yb=y+6*rh+18
d.text((W//2,yb),"« Quand un vieillard meurt,",font=B_(38),fill=N,anchor="mm")
d.text((W//2,yb+52),"c'est une bibliothèque qui brûle. »",font=B_(38),fill=N,anchor="mm")
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-16/ce-quon-perd-avec-la-langue.jpg',quality=92); print(yb)
