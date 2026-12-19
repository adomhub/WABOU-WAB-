from PIL import Image, ImageDraw, ImageFont
W,H=1080,2010
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,250],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((170,170)); im.paste(logo,(50,40),logo)
d.text((250,45),"WABƲƐ",font=B_(120),fill=G); d.text((256,190),"Culture Akposso · Togo & Ghana",font=R_(34),fill=B)
d.rectangle([0,250,W,266],fill=G)
d.text((W//2,330),"NOS ANCIENS CONNAISSENT-ILS",font=B_(52),fill=V,anchor="mm")
d.text((W//2,395),"CES CHANTS DE 1898 ?",font=B_(60),fill=V,anchor="mm")
d.text((W//2,455),"3 chants des morts en ikposso, notés par Plehn",font=R_(32),fill=M,anchor="mm")
def wrap(t,font,maxw):
    out=[];cur=""
    for w in t.split():
        s=(cur+" "+w) if cur else w
        if d.textlength(s,font=font)<=maxw: cur=s
        else: out.append(cur); cur=w
    out.append(cur); return out
CH=[("Chant du pauvre, chanté aussi aux funérailles","mokokoa nabyena gela fadono amoli kana bme","« Je n'ai pas d'habit, je ne danse pas, je n'ai rien, je suis triste : ne riez pas de moi. »"),
("Chant des morts","anwane ewomoli","« La noix de palme se moque du pois » : les vivants mourront aussi."),
("Chant des morts","ukwauno kayamo nadum ba edi ete","« La mort m'a appelé et vous riez de moi, mais bientôt vous la verrez aussi. »")]
y=510; fi=B_(42); ff=R_(32)
for t,ik,fr in CH:
    li=wrap(ik,fi,900); lf=wrap(fr,ff,900)
    h=75+len(li)*56+20+len(lf)*44+25
    d.rounded_rectangle([50,y,1030,y+h],24,fill=B,outline=V,width=4)
    d.rounded_rectangle([50,y,1030,y+60],24,fill=V); d.rectangle([50,y+30,1030,y+60],fill=V)
    d.text((W//2,y+30),t,font=B_(32),fill=G,anchor="mm")
    yy=y+100
    for l in li: d.text((W//2,yy),l,font=fi,fill=V,anchor="mm"); yy+=56
    yy+=10
    for l in lf: d.text((W//2,yy),l,font=ff,fill=N,anchor="mm"); yy+=44
    y+=h+24
d.text((W//2,y+15),"Écriture de 1898, sans les tons : à corriger par nos anciens.",font=R_(28),fill=M,anchor="mm")
y+=60
d.rounded_rectangle([50,y,1030,y+130],24,fill=G)
d.text((W//2,y+40),"Fais écouter ces chants à un ancien",font=B_(38),fill=V,anchor="mm")
d.text((W//2,y+92),"et envoie-nous son chant en vocal !",font=B_(38),fill=V,anchor="mm")
print(y+130,H-345)
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-20/chants-de-1898.jpg',quality=92)
