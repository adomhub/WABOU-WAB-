from PIL import Image, ImageDraw, ImageFont
W,H=1080,1500
V=(0x14,0x53,0x2D); G=(0xF2,0xC1,0x4E); B=(255,255,255); C=(0xF7,0xF3,0xE8); M=(0x7a,0x4a,0x1e); R=(0xB0,0x1E,0x23)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
LOGO=Image.open('publications/logo-wabue.png').convert('RGBA').resize((300,302),Image.LANCZOS)
CARTES=[["ƖLƲ BƲ BƲƐ !"],["ƖLƲ BƲ BƲƐ","KA ƔƐ OO"],["ƖLƲ BƲ BƲƐ","KA MƖ OO."],["ƖWOLOWƲ KƆ","DƲ DƲ MƖ OO"],["ƖLƲ FƖ","KA MƖ OO"],["ƖLƲ FƖ KA","ƆLƲ NƆ LƲ OOO"]]
# (fond carte, couleur texte ikposso, bordure)
THEMES=[(R,B,G),(V,G,G),(C,R,V),(M,B,G),(G,V,V),(C,V,R)]
LINKS=["adomhub.github.io/WABOU-WAB-/","facebook.com/share/1UvgwbjN4x/","TikTok : @alexi.adom2","Groupe : chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ","Chaîne : whatsapp.com/channel/0029VbAKwfT1dAw8pG2amk3u"]
def fit(d,t,fs,maxw):
    while d.textlength(t,font=F(fs))>maxw: fs-=1
    return fs
for i,(lignes,(bg,tx,bd)) in enumerate(zip(CARTES,THEMES),1):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,350],fill=V); im.paste(LOGO,((W-300)//2,24),LOGO); d.rectangle([0,350,W,366],fill=G)
    d.text((W//2,420),"✦  2027  ✦",font=F(54),fill=G if bg!=G else V,anchor="mm") if False else d.text((W//2,425),"2027",font=F(70),fill=R if bg!=R else V,anchor="mm")
    top,bot=480,1010
    d.rounded_rectangle([40,top,1040,bot],40,fill=bg,outline=bd,width=10)
    n=len(lignes); fs=min(fit(d,l,130,W-160) for l in lignes)
    step=fs*1.35; y0=(top+bot)/2-(n-1)*step/2
    for k,l in enumerate(lignes): d.text((W//2,y0+k*step),l,font=F(fs),fill=tx,anchor="mm")
    d.text((W//2,1080),"BONNE ANNÉE 2027",font=F(fit(d,"BONNE ANNÉE 2027",74,W-80)),fill=V,anchor="mm")
    d.rectangle([0,1140,W,H],fill=V)
    d.text((W//2,1190),"ENSEMBLE, GARDONS NOTRE LANGUE VIVANTE !",font=F(fit(d,"ENSEMBLE, GARDONS NOTRE LANGUE VIVANTE !",46,W-50)),fill=G,anchor="mm")
    yy=1250
    for l in LINKS:
        d.text((W//2,yy),l,font=F(fit(d,l,36,W-50)),fill=B,anchor="mm"); yy+=52
    im.save(f'publications/2026-12-31/carte-bonne-annee-{i}.jpg',quality=92)
print("ok")
