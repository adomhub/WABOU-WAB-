from PIL import Image, ImageDraw, ImageFont
import random, math
S=2; W,H=1080*S,2150*S
V=(0x0F,0x3D,0x22); V2=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); G2=(0xC9,0xA2,0x27); B=(255,255,255); R=(0xB0,0x1E,0x23); C=(0xF7,0xF3,0xE8)
F=lambda f,s: ImageFont.truetype(f, s*S)
SB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; SR='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
IT='/usr/share/fonts/truetype/freefont/FreeSerifBoldItalic.ttf'; SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
im=Image.new('RGB',(W,H),V); d=ImageDraw.Draw(im)
# dégradé vertical doux
for y in range(H):
    t=y/H; c=tuple(int(V[i]*(1-t)+V2[i]*t) for i in range(3)); d.line([(0,y),(W,y)],fill=c)
random.seed(7)
for _ in range(260):
    x=random.randint(0,W); y=random.choice([random.randint(0,int(H*0.40)), random.randint(0,H)]) if random.random()<0.85 else random.randint(0,H)
    if int(H*0.42)<y<int(H*0.92) and int(W*0.12)<x<int(W*0.88): continue
    r=random.choice([1,1,2,2,3])*S
    d.ellipse([x-r,y-r,x+r,y+r],fill=random.choice([G,G2,(255,240,200)]))
# double cadre doré
m=28*S; d.rounded_rectangle([m,m,W-m,H-m],40*S,outline=G,width=6*S)
m2=46*S; d.rounded_rectangle([m2,m2,W-m2,H-m2],30*S,outline=G2,width=2*S)
def etoile(cx,cy,R1,R2,col,n=5,rot=-math.pi/2):
    pts=[]
    for i in range(2*n):
        r=R1 if i%2==0 else R2; a=rot+i*math.pi/n
        pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    d.polygon(pts,fill=col)
cx=W//2
# logo + nom
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((150*S,150*S)); im.paste(logo,(cx-75*S,90*S),logo)
d.text((cx,285*S),"WABƲƐ",font=F(SB,62),fill=G,anchor="mm")
# sapin
top=360*S
etoile(cx,top,48*S,20*S,G)
couches=[(top+40*S,150,120),(top+130*S,220,130),(top+230*S,290,140)]
for (y0,lw,h) in couches:
    d.polygon([(cx,y0),(cx-lw*S,y0+h*S),(cx+lw*S,y0+h*S)],fill=(0x1E,0x7A,0x44))
    d.line([(cx-lw*S*0.9,y0+h*S*0.9),(cx+lw*S*0.9,y0+h*S*0.9)],fill=G,width=4*S)
d.rectangle([cx-26*S,top+370*S,cx+26*S,top+420*S],fill=(0x7a,0x4a,0x1e))
for (ox,oy,col) in [(-60,110,R),(70,150,G),(-110,230,G),(20,210,R),(120,260,R),(-20,300,G),(-170,340,R),(90,330,G),(180,345,G)]:
    r=14*S; x=cx+ox*S; y=top+oy*S; d.ellipse([x-r,y-r,x+r,y+r],fill=col,outline=B,width=2*S)
# textes
y=top+500*S
d.text((cx,y),"Joyeux Noël",font=F(IT,120),fill=G,anchor="mm")
y+=125*S
d.line([(cx-300*S,y),(cx+300*S,y)],fill=G2,width=3*S); etoile(cx,y,14*S,6*S,G)
y+=85*S
d.text((cx,y),"Ɩlʋ bʋɛ kaɣɛ,",font=F(SB,72),fill=B,anchor="mm")
y+=95*S
d.text((cx,y),"ɩlʋ bʋ bʋɛ kɛ oo !",font=F(SB,72),fill=B,anchor="mm")
y+=110*S
d.line([(cx-300*S,y),(cx+300*S,y)],fill=G2,width=3*S); etoile(cx,y,14*S,6*S,G)
y+=80*S
d.text((cx,y),"À tous les Akposso",font=F(SB,54),fill=C,anchor="mm")
y+=70*S
d.text((cx,y),"à travers le monde",font=F(SB,54),fill=C,anchor="mm")
y+=70*S
d.text((cx,y),"Togo · Ghana · Diaspora",font=F(SR,40),fill=G,anchor="mm")
y+=75*S
d.text((cx,y),"Paix, santé et joie dans chaque famille",font=F(SR,36),fill=C,anchor="mm")
y+=90*S
d.rounded_rectangle([110*S,y,W-110*S,y+175*S],30*S,fill=G)
d.text((cx,y+55*S),"ENSEMBLE, GARDONS",font=F(SANS,54),fill=V,anchor="mm")
d.text((cx,y+125*S),"NOTRE LANGUE VIVANTE !",font=F(SANS,54),fill=V,anchor="mm")
y+=225*S
for l in ["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]:
    d.text((cx,y),l,font=F(SANS,31),fill=B,anchor="mm"); y+=44*S
print(y//S)
im=im.resize((W//S,H//S),Image.LANCZOS)
im.save('publications/2026-12-25/carte-noel-akposso.jpg',quality=93)
