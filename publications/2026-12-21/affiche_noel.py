from PIL import Image, ImageDraw, ImageFont
W,H=1080,2040
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,260],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((180,180)); im.paste(logo,(50,40),logo)
d.text((260,45),"WABƲƐ",font=B_(130),fill=G); d.text((266,200),"Culture Akposso · Togo & Ghana",font=R_(34),fill=B)
d.rectangle([0,260,W,278],fill=G)
d.text((W//2,350),"SEMAINE DE NOËL",font=B_(84),fill=R,anchor="mm")
d.text((W//2,430),"du lundi 21 au dimanche 27 décembre",font=B_(38),fill=V,anchor="mm")
d.text((W//2,490),"Notre programme dans le groupe WhatsApp",font=R_(34),fill=N,anchor="mm")
jours=[("LUNDI","Le salut de Noël","aussi en vocal sur le site (Prête ta voix)"),
("MARDI","La famille",None),("MERCREDI","Le mini-quiz",None),
("JEUDI","Le plat de fête : le fonio",None),("VENDREDI","Joyeux Noël !","et le proverbe en vocal"),
("SAMEDI","Les prix du marché",None),("DIMANCHE","Merci !","vous choisissez le sujet suivant")]
y=550
for j,t,s in jours:
    h=120 if s else 96
    noel = j=="VENDREDI"
    d.rounded_rectangle([50,y,1030,y+h],22,fill=(R if noel else B),outline=V,width=3)
    d.rounded_rectangle([50,y,330,y+h],22,fill=(G if noel else V))
    d.text((190,y+h//2),j,font=B_(40),fill=(R if noel else G),anchor="mm")
    tc = B if noel else V
    if s:
        d.text((360,y+20),t,font=B_(42),fill=tc); d.text((360,y+72),s,font=R_(29),fill=(B if noel else M))
    else:
        d.text((360,y+h//2),t,font=B_(42),fill=tc,anchor="lm")
    y+=h+16
d.text((W//2,y+30),"Participez : chacun apporte un mot de chez lui !",font=B_(36),fill=M,anchor="mm")
y+=70
d.rounded_rectangle([50,y,1030,y+120],24,fill=R)
d.text((W//2,y+38),"Offre une CARTE DE VŒUX en ikposso !",font=B_(40),fill=B,anchor="mm")
d.text((W//2,y+88),"sur le site : adomhub.github.io/WABOU-WAB-/#cartes",font=B_(30),fill=G,anchor="mm")
print(y+120,H-400)
d.rectangle([0,H-400,W,H],fill=V)
d.text((W//2,H-345),"ENSEMBLE, GARDONS",font=B_(54),fill=G,anchor="mm")
d.text((W//2,H-280),"NOTRE LANGUE VIVANTE !",font=B_(54),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-200
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-21/semaine-de-noel.jpg',quality=92)
