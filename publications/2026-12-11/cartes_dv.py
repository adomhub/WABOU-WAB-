import sys; sys.argv=['x']
exec(open('/tmp/wabou_repo/publications/2026-12-09/cartes.py').read().split("carte_intro('c0.jpg')")[0])
def texte(titre,lignes,out,sous=None,taille=64):
    im=fond(); entete(im); d=ImageDraw.Draw(im)
    d.rounded_rectangle([60,300,1020,470],50,fill=G); centre(d,385,titre,BF(64 if len(titre)<22 else 52),V2)
    y=max(640,1000-(len(lignes)-1)*75)
    for l in lignes: centre(d,y,l,BF(taille),B); y+=145
    if sous: centre(d,y+40,sous,RF(46),G)
    im.save(out,quality=92)
def intro(out):
    im=fond(); d=ImageDraw.Draw(im)
    lg=LOGO.resize((300,300)); im.paste(lg,(W//2-150,300),lg)
    centre(d,740,"WABƲƐ",BF(170),G)
    centre(d,1000,"Tu parles ikposso ?",BF(84),B)
    d.rounded_rectangle([90,1140,990,1360],50,fill=G)
    centre(d,1210,"Ta voix est",BF(74),V2); centre(d,1295,"précieuse !",BF(74),V2)
    centre(d,1560,"Donne ta voix à l'ikposso",RF(52),B)
    im.save(out,quality=92)
def fin(out):
    im=fond(); d=ImageDraw.Draw(im)
    lg=LOGO.resize((230,230)); im.paste(lg,(W//2-115,170),lg)
    centre(d,520,"WABƲƐ",BF(150),G)
    centre(d,700,"Donne ta voix !",BF(84),B)
    centre(d,800,"Dix minutes suffisent.",RF(48),B)
    d.rounded_rectangle([60,920,1020,1100],40,fill=G)
    centre(d,980,"ENSEMBLE, GARDONS",BF(58),V2); centre(d,1050,"NOTRE LANGUE VIVANTE !",BF(58),V2)
    L=[("Site","adomhub.github.io/WABOU-WAB-/"),("Facebook","facebook.com/share/1UvgwbjN4x/"),("TikTok","@alexi.adom2"),("WhatsApp","chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ")]
    y=1220
    for a,b_ in L:
        centre(d,y,a,BF(40),G); centre(d,y+55,b_,BF(38) if len(b_)<34 else BF(33),B); y+=145
    centre(d,1840,"Partage cette vidéo à ta famille",RF(42),B)
    im.save(out,quality=92)
intro('c0.jpg')
etape('s1.jpg','','L\'ikposso sur Common Voice',"Depuis le 27 novembre 2026,\ngrâce à WABƲƐ",'c1.jpg')
texte("À quoi servent les voix ?",["La dictée en ikposso","Des traducteurs","ikposso ↔ français","Des assistants","qui parlent ikposso"],'c2.jpg',taille=60)
texte("Une seule voix ne suffit pas",["Hommes · Femmes","Jeunes · Anciens","Wawa · Amou · Ogou","Jasikan · Kadjebi","La diaspora"],'c3.jpg')
etape('s2.jpg','1','Ouvre WABƲƐ',"Touche « Enregistrer ma voix\nen ikposso »",'c4.jpg')
texte("C'est simple",["2. Crée ton compte gratuit","3. Choisis « Ikposso »","4. Touche le micro 🎤".replace(' 🎤',''),"et réponds en ikposso","5. Touche « Submit »"],'c5.jpg',taille=56)
texte("C'est gratuit",["Ton nom n'est pas","publié avec ta voix"],'c6.jpg',taille=70)
texte("10 minutes de ta voix",["c'est un cadeau","pour nos enfants"],'c7.jpg',taille=80)
fin('c8.jpg'); print('ok')
