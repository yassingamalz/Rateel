import sys,json,shutil
sys.path.insert(0,'../page'); from questions import Q
S={}  # short question, picture override, short options, what is being done now
S['L2']=[("Le quattro regole hanno ognuna una frase breve, presa dal senso del libro. Vanno bene?","08",["Sì","No, le cambio"],"«تَبْقَى النُّونُ وَاضِحَةً» · «تَدْخُلُ النُّونُ فِي الْحَرْفِ الَّذِي بَعْدَهَا» · «تُقْلَبُ النُّونُ مِيمًا» · «تُخْفَى النُّونُ، وَتَبْقَى غُنَّتُهَا»"),
("Per l'idghām, quale esempio mostriamo?","08",["La lām, senza ghunna","Una lettera con ghunna"],"La lām è il caso più facile da vedere. Le due specie si spiegano nelle lezioni 4 e 5."),
("Nel tanwīn con due kasra, quale kasra diventa noon?","04",["Quella di sotto","Quella di sopra"],"Il libro dice solo «la seconda»."),
("Da dove parte l'ascolto di 27:8?","09",["Da «أَنۢ بُورِكَ»","Dall'inizio del versetto"],"In tutti e due i casi arriva alla fine della frase.")]
S['L3']=[("Come segniamo le due lettere che restano separate?","05",["Due fiamme separate","Un arco, come nell'iqlāb"],"L'arco unisce le lettere, e qui direbbe il contrario della regola."),
("Mostriamo l'errore di nascondere la noon?","08",["Sì, con la nuvola corallo","No, solo a voce"],""),
("La frase «tranne nella lettura di Abū Jaʿfar» resta?","03",["Toglila","Tienila"],"È nel libro (p. 306), ma per chi comincia può essere di troppo.")]
S['L4']=[("L'ascolto di 68:1: al-Ḥuṣarī si ferma dopo «نٓ», quindi la regola non si sente. Che facciamo?","11",["Togli l'ascolto","Cerca un recitatore che non si ferma","Tienilo e di' che qui si ferma"],"La spiegazione resta comunque, nel passo prima."),
("Accorciamo la lezione?","06",["Sì, circa 4:20","No, circa 4:50"],"Si uniscono due passi vicini e dei gradi della ghunna resta solo il primo."),
("Il punto della noon come goccia d'oro, per indicare la ghunna: va bene?","04",["Sì","No, punto normale"],"È un'immagine per ricordare, non una regola del libro.")]
S['L5']=[("Che parola usiamo per la noon e la sua ghunna?","04",["«مُدْغَمَةٌ», fusa","«تَذْهَبُ», se ne va"],"La prima è quella del libro (p. 285), la seconda è più semplice."),
("In «مَنۡۜ رَاقٖ» (75:27) c'è una breve pausa e niente idghām. Lo diciamo già qui?",None,["No, si spiega in U9.L2","Sì, aggiungi una frase"],""),
("L'ascolto di 18:2 dura circa 17 secondi, mentre sullo schermo restano quattro parole. Va bene?",None,["Sì, fino alla fine della frase","No, sfuma dopo «لَّدُنۡهُ», circa 5 secondi"],"La prima segue la tua regola: la voce arriva sempre alla fine della frase.")]
S['L7']=[("L'apertura ha la forma della lettera seguente. Si capisce che la noon resta noon?","03",["Sì, si capisce","No, serve un altro segno"],"È la bocca già pronta per la lettera dopo (libro, p. 301)."),
("Davanti a qāf e kāf l'imposta si chiude: niente soffio dalla bocca, la ghunna continua dal naso. Va bene?","07",["Sì","No, cambia"],"Libro, p. 301-302."),
("Il versetto 84:19 si ascolta intero?","09",["Sì, intero","No, solo da «طَبَقًا»"],"")]
L=[]
for k in S:
    q=[]
    for i,(t,p,o,n) in enumerate(S[k]):
        if p: shutil.copy(f'../page/out/img/{k}-{p}.jpg',f'out/img/{k}-{p}.jpg')
        q.append(dict(id=f'{k}-{i}',t=t,p=f'img/{k}-{p}.jpg' if p else '',o=o,n=n))
    L.append(dict(k=k,name=Q[k][0],q=q))
L.append(dict(k='V',name='La voce del maestro',q=[dict(id='V-0',t="Queste due frasi della lezione 2 vengono da due versioni della stessa voce. Senti differenza?",p='',a=['a/a.mp3','a/b.mp3'],
 o=["Si sente: rifai tutto con una sola","Non si sente: tieni quelle fatte"],n="Io non posso ascoltarle. Rifare costa altre richieste di voce, cioè qualche giorno in più.")]))
open('out/index.html','w').write(open('tpl.html').read().replace('/*DATA*/',json.dumps(L,ensure_ascii=False).replace('<','\\u003c')))
print(sum(len(l['q']) for l in L))
