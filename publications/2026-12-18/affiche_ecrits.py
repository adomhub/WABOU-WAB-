from PIL import Image, ImageDraw, ImageFont
W,H=1080,2300
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,250],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((170,170)); im.paste(logo,(50,40),logo)
d.text((250,45),"WABƲƐ",font=B_(120),fill=G); d.text((256,190),"Culture Akposso · Togo & Ghana",font=R_(34),fill=B)
d.rectangle([0,250,W,266],fill=G)
d.text((W//2,325),"CE QUE NOS ANCÊTRES",font=B_(56),fill=V,anchor="mm")
d.text((W//2,392),"ONT LAISSÉ PAR ÉCRIT",font=B_(56),fill=V,anchor="mm")
T=[("1896","Plehn visite nos villages"),("1907","Müller : Ɩwolowʋ, semaine de 5 jours"),("1909","Wolf : 1ʳᵉ grammaire + 5 contes"),
("1981","Grammaire de Wolf traduite (Lomé)"),("1987","Thèse d'A. A. Eklo (Tomégbé)"),("2006","Nos anciens conseils d'anciens"),("2013","L'ikposso, langue à tons")]
y=450
d.rounded_rectangle([50,y,1030,y+40+len(T)*62],24,fill=B,outline=V,width=4)
y+=50
for a,t in T:
    d.text((80,y),a,font=B_(36),fill=M,anchor="lm"); d.text((215,y),t,font=B_(33),fill=N,anchor="lm"); y+=62
y+=20
d.text((W//2,y+15),"MOTS IKPOSSO RETROUVÉS",font=B_(46),fill=V,anchor="mm")
d.text((W//2,y+68),"écrits comme le Père Wolf en 1909",font=R_(30),fill=M,anchor="mm")
Wd=[("Uwolöwu","Dieu "),("avä","ciel"),("uti","terre"),("olu","humain"),("una","mère"),("uvla","frère"),("anyele","oncle maternel"),("ekute","maison"),
("isi","igname"),("unyi","éléphant"),("ovli","buffle"),("ogba","lézard"),("dodo","tambour"),("ilo","flûte"),("akövi","jumeaux"),("ikple","flèche")]
y+=110
d.rounded_rectangle([50,y,1030,y+30+8*60],24,fill=B,outline=V,width=4)
for i,(w,s) in enumerate(Wd):
    col=i%2; row=i//2; x=85+col*480; yy=y+45+row*60
    d.text((x,yy),w,font=B_(33 if len(w)>6 else 36),fill=V,anchor="lm"); d.text((x+215,yy),"= "+s,font=R_(30),fill=N,anchor="lm")
y+=30+8*60+25
d.rounded_rectangle([50,y,1030,y+170],24,fill=V)
d.text((W//2,y+45),"Compter en 1909",font=B_(38),fill=G,anchor="mm")
d.text((W//2,y+100),"edi 1 · efoä 2 · elä 3 · enä 4 · etü 5",font=B_(34),fill=B,anchor="mm")
d.text((W//2,y+145),"idyö 10 · gböwä 100",font=B_(34),fill=B,anchor="mm")
y+=195
d.text((W//2,y+15),"Nos anciens les reconnaissent ?",font=B_(36),fill=M,anchor="mm")
d.text((W//2,y+62),"Dites-le en vocal dans le groupe !",font=B_(36),fill=M,anchor="mm")
print(y+90, H-345)
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
L=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-12-18/ecrits-ikposso-depuis-1909.jpg',quality=92)
