from PIL import Image, ImageDraw, ImageFont
W,H=1080,1800
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); N=(25,25,25)
B_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
R_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
im=Image.new('RGB',(W,H),B); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,560],fill=V)
logo=Image.open('publications/logo-wabue-w.png').resize((230,230)); im.paste(logo,(60,50),logo)
d.text((320,70),"WABƲƐ",font=B_(170),fill=G)
d.text((326,270),"NOUS SOMMES BIEN",font=B_(58),fill=B)
d.text((62,390),"Le nom de notre application",font=R_(40),fill=G)
d.text((62,445),"pour la langue ikposso",font=R_(40),fill=G)
d.rectangle([0,560,W,585],fill=G)
y=620
def titre(t):
    global y; d.text((60,y),t,font=B_(46),fill=V); y+=70
titre("COMMENT LIRE ?")
d.text((60,y),"WABƲƐ  =  Wa - bou - è",font=B_(66),fill=N); y+=95
d.text((60,y),"Ʋ  =  « ou »  comme dans « nous »",font=R_(42),fill=N); y+=58
d.text((60,y),"Ɛ  =  « è »  comme dans « mère »",font=R_(42),fill=N); y+=85
titre("ÇA VEUT DIRE QUOI ?")
d.text((60,y),"Je suis bien, tu es bien,",font=B_(56),fill=N); y+=70
d.text((60,y),"nous sommes bien.",font=B_(56),fill=N); y+=95
titre("NOS COULEURS")
d.rounded_rectangle([60,y,515,y+90],22,fill=V); d.text((287,y+45),"Vert de nos montagnes",font=B_(30),fill=B,anchor="mm")
d.rounded_rectangle([565,y,1020,y+90],22,fill=G); d.text((792,y+45),"Or du fonio (ɔva)",font=B_(32),fill=V,anchor="mm")
y+=135
d.rectangle([0,H-380,W,H],fill=V)
d.text((W//2,H-330),"ENSEMBLE, GARDONS",font=B_(54),fill=G,anchor="mm")
d.text((W//2,H-265),"NOTRE LANGUE VIVANTE !",font=B_(54),fill=G,anchor="mm")
L=["🌐 adomhub.github.io/WABOU-WAB-/","Facebook : facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","WhatsApp : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"]
L[0]="Site : adomhub.github.io/WABOU-WAB-/"
yy=H-190
for l in L: d.text((W//2,yy),l,font=B_(30),fill=B,anchor="mm"); yy+=44
im.save('publications/2026-11-29/nom-wabue.jpg',quality=92)
print(y)
