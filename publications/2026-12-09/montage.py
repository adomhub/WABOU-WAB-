import sys; sys.path.insert(0,'/tmp/tuto')
import importlib.util
spec=importlib.util.spec_from_file_location('c','/tmp/tuto/cartes.py')
src=open('/tmp/tuto/cartes.py').read().split("carte_intro('c0.jpg')")[0]
g={}; exec(src,g)
E=g['etape']
E('a_accueil.jpg','','Bienvenue sur WABƲƐ',"La langue et la culture akposso\nau Togo et au Ghana",'p0.jpg')
E('b_dico.jpg','','Le dictionnaire',"Des centaines de mots ikposso\nen français et en anglais",'p1.jpg')
E('c_chat.jpg','','Le chat',"Écris un mot : WABƲƐ te répond\net tu écoutes la prononciation",'p2.jpg')
E('d_quiz.jpg','','Le quiz',"Apprends en t'amusant,\nmême sans internet",'p3.jpg')
E('e_culture.jpg','','La culture',"Proverbes, contes\net culture akposso",'p4.jpg')
E('f_proposer.jpg','','Proposer un mot',"Chaque mot est vérifié\navant d'entrer dans le dictionnaire",'p5.jpg')
g['carte_fin']('p6.jpg'); print('ok')
