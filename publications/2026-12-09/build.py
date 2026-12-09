import json, subprocess, os
from PIL import Image, ImageDraw
src=open('/tmp/tuto/cartes.py').read().split("carte_intro('c0.jpg')")[0]
g={}; exec(src,g)
fond,entete,etape,centre,BF,RF,G,V2,B,W,H=[g[k] for k in ['fond','entete','etape','centre','BF','RF','G','V2','B','W','H']]
I='/tmp/grand/img/'
def image_card(path,titre,leg,out):
    im=fond(); entete(im); d=ImageDraw.Draw(im)
    d.rounded_rectangle([60,185,1020,265],40,fill=G); d.text((W//2,225),titre,font=BF(44),fill=V2,anchor='mm')
    p=Image.open(path).convert('RGB'); k=min(960/p.width,1380/p.height); p=p.resize((int(p.width*k),int(p.height*k))); x=(W-p.width)//2; y=300+(1380-p.height)//2
    im.paste(p,(x,y)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([50,1705,1030,1865],36,fill=(0,0,0)); ls=leg.split('\n'); yy=1785-(len(ls)-1)*30
    for l in ls: centre(d,yy,l,BF(46),B); yy+=60
    im.save(out,quality=92)
def text_card(titre,lignes,out,grand=None):
    im=fond(); entete(im); d=ImageDraw.Draw(im)
    d.rounded_rectangle([60,185,1020,265],40,fill=G); d.text((W//2,225),titre,font=BF(44),fill=V2,anchor='mm')
    y=620
    if grand: centre(d,y,grand,BF(120),G); y+=200
    for l,big in lignes:
        centre(d,y,l,BF(56) if big else RF(48),G if big else B); y+=95 if big else 80
    im.save(out,quality=92)
os.makedirs('f',exist_ok=True)
S=[]  # (fichier, partie)
def E(img,t,l,part): n=f'f/{len(S):02d}.jpg'; etape(I+img,'',t,l,n); S.append((n,part))
def C(fn,part,*a,**k): n=f'f/{len(S):02d}.jpg'; fn(*a,n,**k) if fn is image_card else fn(*a,n,**k); S.append((n,part))
E('accueil.jpg','Bienvenue sur WABƲƐ',"La langue ikposso et le peuple akposso\nau Togo et au Ghana",0)
E('dico.jpg','Apprendre : le dictionnaire',"Des centaines de mots ikposso\nen français et en anglais",1)
E('quiz.jpg','Apprendre : le quiz',"Écoute et choisis le bon sens",1)
E('parcours.jpg','Apprendre : ton parcours',"Une leçon après l'autre,\nselon ton niveau",1)
E('chat.jpg','Le chat',"Il te répond avec\nla vraie prononciation",1)
E('trad.jpg','Le traducteur',"Seulement des traductions vérifiées",1)
E('dialogues.jpg','Les dialogues',"Pour la vie de tous les jours",1)
E('clavier.jpg','Le clavier ikposso',"Toutes nos lettres spéciales",2)
C(image_card,2,'/tmp/wabou_repo/publications/annonce-clavier-ikposso.png','Appli clavier Android',"Le clavier WABƲƐ pour Android")
C(image_card,2,'/tmp/wabou_repo/clavier/apercu-stickers.jpg','30 stickers WhatsApp',"Pour saluer et remercier en famille")
E('culture.jpg','La culture',"Traditions et repères\ndu peuple akposso",3)
E('calendrier.jpg','Le calendrier traditionnel',"Le cycle de 5 jours\ndes marchés",3)
E('arbre.jpg','Ton arbre de famille',"Place ta famille\net entends les noms en ikposso",3)
E('cartes.jpg','La communauté',"Des cartes de vœux en ikposso\nà envoyer sur WhatsApp",4)
C(lambda o: etape('/tmp/pres/f_proposer.jpg','','Proposer un mot',"Chaque mot est vérifié\navant d'être publié",o),4)
E('marches.jpg','La vie pratique',"Les marchés de la semaine",5)
E('formations.jpg','Formations et métiers',"Apprendre, gagner sa vie,\nrester au pays",5)
C(text_card,6,'Partout avec toi',[('Marche même sans internet',True),('Français et anglais',True),("S'installe comme une application",True)])
E('anglais.jpg','In English too',"Tout le site existe en anglais",6)
C(text_card,6,'On nous trouve sur',[('Facebook',True),('TikTok',True),('YouTube',True),('Groupe WhatsApp',True)])
E('commonvoice.jpg','Mozilla Common Voice',"L'ikposso y est entré\nle 27 novembre 2026",6)
C(text_card,6,'Bientôt dans nos téléphones',[('Demande en cours',True),('auprès d\'Unicode (CLDR)',False),('pour que l\'ikposso',False),('entre dans les téléphones',False)])
C(text_card,7,'Comment WABƲƐ grandit',[('ABUESA-IA  →  WABƲƐ',True),('Plus de 200 visiteurs',True),('De nouveaux mots,',False),('de nouvelles voix,',False),('de nouvelles fonctions',False),('chaque semaine',False)])
C(text_card,7,'La dictée vocale ikposso',[('Déjà commencée',True),('Bientôt : tu parles,',False),('WABƲƐ écrit pour toi',False)])
C(lambda o: g['carte_fin'](o),8)
json.dump(S,open('scenes_files.json','w')); print(len(S))
