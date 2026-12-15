from PIL import Image, ImageDraw, ImageFont
import sys
out=sys.argv[1]
W,H=1080,1920
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,330],fill=V)
logo=Image.open('publications/logo-wabue-w.png').convert('RGBA').resize((200,200)); im.paste(logo,(60,60),logo)
d.text((290,60),"WABƲƐ",font=B_(150),fill=G)
d.text((298,245),"Culture Akposso · Togo & Ghana",font=R_(38),fill=B)
d.rectangle([0,330,W,350],fill=G)
d.text((W//2,420),"NOUVEAU",font=B_(46),fill=M,anchor="mm")
d.text((W//2,495),"L'ALPHABET IKPOSSO",font=B_(72),fill=V,anchor="mm")
d.text((W//2,565),"34 lettres, de a à z",font=B_(44),fill=N,anchor="mm")
d.text((W//2,617),"New: the Ikposso alphabet, 34 letters",font=R_(32),fill=N,anchor="mm")
L=["a","ɐ","b","d","ɖ","dz","e","ǝ","ɛ","f","g","gb","ɣ","h","ɩ","k","kp","l","m","n","ny","ŋ","o","ɔ","p","r","s","t","ts","ʋ","v","w","y","z"]
cols=6; cw=150; chh=104; gap=12
gw=cols*cw+(cols-1)*gap; x0=(W-gw)//2; y0=660
for i,l in enumerate(L):
    r,c=divmod(i,cols)
    if r==5: # last row (4 letters) centered
        x=(W-(4*cw+3*gap))//2+c*(cw+gap)
    else: x=x0+c*(cw+gap)
    y=y0+r*(chh+gap)
    special=l in ["ɐ","ɖ","dz","ǝ","ɛ","gb","ɣ","ɩ","kp","ny","ŋ","ɔ","ts","ʋ"]
    d.rounded_rectangle([x,y,x+cw,y+chh],22,fill=(V if special else B),outline=V,width=4)
    d.text((x+cw//2,y+chh//2),l,font=B_(62),fill=(G if special else V),anchor="mm")
yb=y0+6*(chh+gap)+20
d.text((W//2,yb),"En vert : les lettres spéciales de l'ikposso",font=R_(32),fill=M,anchor="mm")
d.text((W//2,yb+62),"Menu ☰ → Apprendre → Alphabet ikposso",font=B_(40),fill=V,anchor="mm")
d.text((W//2,yb+112),"La prononciation de chaque lettre arrive bientôt !",font=R_(34),fill=N,anchor="mm")
d.rectangle([0,H-345,W,H],fill=V)
d.text((W//2,H-300),"ENSEMBLE, GARDONS",font=B_(44),fill=G,anchor="mm")
d.text((W//2,H-250),"NOTRE LANGUE VIVANTE !",font=B_(44),fill=G,anchor="mm")
LK=["Site : adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
yy=H-190
for l in LK: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save(out,quality=92); print(yb+112)
