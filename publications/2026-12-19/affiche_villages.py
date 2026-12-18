from PIL import Image, ImageDraw, ImageFont
W,H=1080,2030
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,250],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((170,170)); im.paste(logo,(50,40),logo)
d.text((250,45),"WABƲƐ",font=B_(120),fill=G); d.text((256,190),"Culture Akposso · Togo & Ghana",font=R_(34),fill=B)
d.rectangle([0,250,W,266],fill=G)
d.text((W//2,325),"NOS VILLAGES EN 1909",font=B_(64),fill=V,anchor="mm")
d.text((W//2,390),"leurs noms akposso, notés par le Père Wolf",font=R_(32),fill=M,anchor="mm")
def wrap(words,font,maxw):
    lines=[];cur=""
    for w in words:
        t=(cur+" · "+w) if cur else w
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
R=[("LOGBO",["Ogome (Agomé)","Ebeva","Uvu","Afeye","Azigodo","Enawa (Anawumé)","Avedye","Agbadya","Igbowu","Atsakpali","Idifiniwu"]),
("UMA",["Uyo (Ayomé)","Izitse (Ezimé)","Emla (Amlamé)","Agadyi","Ulita"]),
("UWI",["Udye","Ebena","Muna","Gado","Oku","Gbanaka","Gobe","Afogbega","Dokatse","Kasibo"]),
("IKPONA",["Uwunabe","Imusa","Idifiu","Okpawe","Iwa","Otadi","Klabe","Yade","Yala","Game","Adyasiwewe"]),
("KPLAVE",["Unue ou Nme (Sodo)","Ublo","Ile"])]
y=440; f=B_(34)
for name,vs in R:
    ls=wrap(vs,f,900)
    h=80+len(ls)*50
    d.rounded_rectangle([50,y,1030,y+h],24,fill=B,outline=V,width=4)
    d.rounded_rectangle([50,y,1030,y+62],24,fill=V); d.rectangle([50,y+30,1030,y+62],fill=V)
    d.text((W//2,y+31),name,font=B_(40),fill=G,anchor="mm")
    for i,l in enumerate(ls): d.text((W//2,y+95+i*50),l,font=f,fill=N,anchor="mm")
    y+=h+22
d.rounded_rectangle([50,y,1030,y+80],24,fill=G)
d.text((W//2,y+40),"Atakpamé se disait : Odima",font=B_(40),fill=V,anchor="mm")
y+=105
d.text((W//2,y+10),"Reconnais-tu ton village ?",font=B_(42),fill=M,anchor="mm")
d.text((W//2,y+62),"Dis-nous son nom akposso en vocal !",font=B_(34),fill=M,anchor="mm")
print(y+90,H-345)
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-19/nos-villages-en-1909.jpg',quality=92)
