from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920
V=(0x14,0x53,0x2D); V2=(0x0B,0x33,0x1B); G=(0xF2,0xC1,0x4E); B=(255,255,255)
BF=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
RF=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
LOGO=Image.open('/tmp/wabou_repo/publications/logo-wabue-w.png').convert('RGBA')
def fond():
    im=Image.new('RGB',(W,H),V2); d=ImageDraw.Draw(im)
    for i in range(0,H,8):
        t=i/H; c=tuple(int(V2[k]+(V[k]-V2[k])*(1-abs(t-.45)*1.6 if abs(t-.45)<.6 else 0)) for k in range(3)); d.rectangle([0,i,W,i+8],fill=c)
    return im
def centre(d,y,txt,f,col):
    d.text((W//2,y),txt,font=f,fill=col,anchor='mm')
def entete(im):
    lg=LOGO.resize((110,110)); im.paste(lg,(60,40),lg)
    d=ImageDraw.Draw(im); d.text((190,52),"WABƲƐ",font=BF(78),fill=G)
def etape(src,num,titre,legende,out):
    im=fond(); entete(im); d=ImageDraw.Draw(im)
    # pastille étape
    d.rounded_rectangle([60,185,1020,265],40,fill=G)
    d.text((W//2,225),f"{num}  {titre}" if num else titre,font=BF(44),fill=V2,anchor='mm')
    ph=Image.open(src).convert('RGB').resize((765,1360))
    m=Image.new('L',ph.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,764,1359],46,fill=255)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([157,305,157+765,305+1360],50,fill=(0,0,0,150))
    sh=sh.filter(ImageFilter.GaussianBlur(22)); im.paste(sh,(0,14),sh)
    ImageDraw.Draw(im).rounded_rectangle([149,287,149+781,287+1376],54,fill=(25,25,25))
    im.paste(ph,(157,295),m)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle([50,1705,1030,1865],36,fill=(0,0,0))
    lignes=legende.split('\n')
    y=1785-(len(lignes)-1)*30
    for l in lignes: centre(d,y,l,BF(46),B); y+=60
    im.save(out,quality=92)
def carte_intro(out):
    im=fond(); d=ImageDraw.Draw(im)
    lg=LOGO.resize((330,330)); im.paste(lg,(W//2-165,360),lg)
    centre(d,830,"WABƲƐ",BF(190),G)
    centre(d,1010,"Le dictionnaire de la langue ikposso",RF(44),B)
    d.rounded_rectangle([90,1180,990,1400],50,fill=G)
    centre(d,1250,"Proposer un mot",BF(78),V2)
    centre(d,1335,"en 5 étapes simples",BF(54),V2)
    centre(d,1560,"C'est gratuit, et le dictionnaire",RF(46),B)
    centre(d,1625,"grandit grâce à nous tous.",RF(46),B)
    im.save(out,quality=92)
def carte_merci(out):
    im=fond(); entete(im); d=ImageDraw.Draw(im)
    centre(d,640,"🌱",BF(10),G)
    d.ellipse([W//2-150,450,W//2+150,750],fill=G); centre(d,600,"✓",BF(220),V2)
    centre(d,900,"Merci !",BF(110),G)
    centre(d,1060,"Ton mot arrive chez Alexi.",RF(52),B)
    centre(d,1140,"Il le vérifie avant de l'ajouter",RF(52),B)
    centre(d,1220,"au dictionnaire.",RF(52),B)
    centre(d,1420,"Rien n'est publié sans vérification.",BF(44),G)
    im.save(out,quality=92)
def carte_fin(out):
    im=fond(); d=ImageDraw.Draw(im)
    lg=LOGO.resize((230,230)); im.paste(lg,(W//2-115,170),lg)
    centre(d,520,"WABƲƐ",BF(150),G)
    centre(d,700,"À toi de jouer !",BF(80),B)
    centre(d,800,"Un seul mot, c'est déjà beaucoup.",RF(46),B)
    d.rounded_rectangle([60,920,1020,1100],40,fill=G)
    centre(d,980,"ENSEMBLE, GARDONS",BF(58),V2); centre(d,1050,"NOTRE LANGUE VIVANTE !",BF(58),V2)
    L=[("Site","adomhub.github.io/WABOU-WAB-/"),("Facebook","facebook.com/share/1UvgwbjN4x/"),("TikTok","@alexi.adom2"),("WhatsApp","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ")]
    y=1220
    for a,b_ in L:
        centre(d,y,a,BF(40),G); centre(d,y+55,b_,BF(38) if len(b_)<34 else BF(33),B); y+=150
    centre(d,1840,"Partage cette vidéo à ta famille 💚".replace(' 💚',''),RF(42),B)
    im.save(out,quality=92)
carte_intro('c0.jpg')
etape('s1.jpg','1','Ouvre WABƲƐ',"Va sur le site WABƲƐ\nsur ton téléphone",'c1.jpg')
etape('s2.jpg','2','Le bouton marron',"Sur l'accueil, touche\n« Proposer un mot ikposso »",'c2.jpg')
etape('s3.jpg','3','Le formulaire',"Le formulaire s'ouvre",'c3.jpg')
etape('s4.jpg','3','Le clavier ikposso',"Les lettres spéciales\nsont tout en haut",'c4.jpg')
etape('s5.jpg','4','Écris le mot et son sens',"Le mot en ikposso, puis son sens\nen français (l'anglais est facultatif)",'c5.jpg')
etape('s6.jpg','5','Envoie',"Touche « Envoyer le mot »",'c6.jpg')
carte_merci('c7.jpg'); carte_fin('c8.jpg'); print('ok')
