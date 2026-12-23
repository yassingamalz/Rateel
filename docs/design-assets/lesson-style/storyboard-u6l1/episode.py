# Storyboard anime U6.L1 «الْمَدُّ الطَّبِيعِيُّ» (first lesson of the mudūd), 2026-12-23. Italian for the owner.
# Script: lessons-video/content/U6.L1.json (branch ccr-384976f6-t68ffu). Qur'anic text: quran.com text_qpc_hafs.
# img = key frame of the U0.L2 episode reused as the place / look (None = new key frame to draw with Codex).

LEARNED = [
 ("«Sembra fatto in codice»", "Niente più forme, icone o pannelli disegnati dal motore sopra la scena: tutto ciò che si vede è un disegno anime di Codex. "
  "Il movimento viene da pose disegnate (3–4 per azione invece di 2) e da camera, luce, acqua e vento. Il motore aggiunge solo il testo arabo e le luci."),
 ("«L'arabo non è scritto bene»", "Testo coranico da quran.com (Hafs di Madina) nel font KFGQPC Hafs, come quran.com; parole arabe della lezione nello stesso font. "
  "I font sono controllati a ogni render (nella v1 non si caricavano). Niente riquadri grigi dietro le parole: la parola letta si accende in oro."),
 ("«La schermata è brutta»", "Un solo testo alla volta, grande, nel posto naturale della scena (il lawḥ, la pagina, il cielo); mai sopra i personaggi; "
  "luce calda, sfondi pieni di dettagli come nella v2, che ti era piaciuta di più."),
]

E = {
 "id": "u6l1", "code": "U6.L1", "title": "الْمَدُّ الطَّبِيعِيُّ", "it": "Puntata · Il suono che si allunga",
 "plot": "Mattina di vento. L'allievo arriva al kuttāb tirando un aquilone: il filo si allunga e si accorcia nelle sue mani. Il maestro gli fa vedere che anche la voce si allunga, ma solo su tre lettere. "
         "Con le perle del suo rosario gli insegna a contare il tempo: una perla, una ḥaraka. L'allievo conta «بَ بَ» e scopre «بَا». "
         "Il maestro gli mostra i cinque gradini del minareto (le cinque misure) e lo fa ascoltare al-Ḥuṣarī. Al tramonto, sul fiume, l'allievo esagera l'ultima parola di al-Aʿlā e il filo dell'aquilone gli si aggroviglia: "
         "quattro piccole gag degli errori. Di notte, al pozzo, lava il lawḥ e ripete le quattro cose imparate.",
 "shots": [
  {"n":"1 · s01 · ~8 s","t":"L'aquilone","img":None,"key":"Spianata davanti al kuttāb al mattino, vento: l'allievo tira un aquilone di carta (senza scritte), il filo tra le mani, i compagni che guardano in alto.",
   "motion":"4 pose: l'allievo lascia correre il filo, poi lo riprende; l'aquilone sale; veste e kufi nel vento; nuvole che corrono.","text":"Sul lawḥ appeso alla cintura: «الْمَدُّ الطَّبِيعِيُّ».","voice":"Benvenuto alla prima lezione dei mudūd: oggi il madd naturale."},
  {"n":"2 · s02 · ~14 s","t":"Allungare","img":None,"key":"Primo piano delle mani dell'allievo che lasciano scorrere il filo, l'aquilone piccolo in cielo; poi il maestro che indica il cielo.",
   "motion":"Il filo scorre tra le dita e si allunga, la luce del sole lungo il filo; il maestro abbassa la mano.","text":"Nel cielo, accanto al filo: «الْمَدُّ», poi sotto «الزِّيَادَةُ وَالتَّطْوِيلُ»; poi sul lawḥ «إِطَالَةُ الصَّوْتِ».","voice":"Il madd nella lingua: aumento e allungamento; nel tajwīd: allungare la voce con una lettera di madd."},
  {"n":"3 · s03 · ~16 s","t":"Tre lettere","img":"k03","key":"Il lawḥ sulle ginocchia dell'allievo, la mano del maestro che scrive (come nella puntata 2).",
   "motion":"Il calamo scrive tre lettere una dopo l'altra; la mano del maestro si sposta.","text":"«ـَا» «ـُو» «ـِي» scritte a penna; in ognuna la ḥaraka prima della lettera si accende dello stesso oro della lettera (fatḥa–alif, ḍamma–wāw, kasra–yāʾ).","voice":"Le lettere del madd sono tre: alif, wāw e yāʾ sākine, con prima la ḥaraka che le si addice."},
  {"n":"4 · s04 · ~13 s","t":"Due rami","img":"k11","key":"Il fiume al tramonto della puntata 2, visto più in alto: il fiume si divide in due rami, uno liscio e uno che si gonfia contro una roccia.",
   "motion":"L'acqua scorre nei due rami; nel secondo l'onda sale sulla roccia; canne nel vento.","text":"«أَصْلِيٌّ» sul ramo liscio, «فَرْعِيٌّ» sul ramo che si gonfia, sotto «هَمْزٌ أَوْ سُكُونٌ».","voice":"Il madd è di due tipi: originario (il naturale) e derivato, più di due ḥarakāt, per una hamza o un sukūn."},
  {"n":"5 · s05 · ~12 s","t":"Senza la sua lettera","img":"k10","key":"Gag chibi: l'allievo dice «قَالَ» senza l'alif e la parola gli cade dalle mani come una tazza che si rompe; i compagni ridono.",
   "motion":"4 pose da gag: bocca chiusa di colpo, la parola che cade, l'allievo sorpreso, il maestro che la raccoglie.","text":"«قَالَ» che si incrina e si ricompone quando torna l'alif.","voice":"Il madd naturale è quello senza cui la lettera non sta in piedi, e non dipende da hamza né sukūn."},
  {"n":"6 · s06 · ~12 s","t":"Una perla","img":None,"key":"Primo piano delle mani del maestro con un rosario di legno, l'allievo che guarda da vicino; luce del portico.",
   "motion":"Una perla scorre sul filo con un piccolo clic; il pollice del maestro si muove.","text":"«بَ» si accende al passaggio della perla; poi «الْحَرَكَةُ».","voice":"Il tempo dei mudūd si misura in ḥarakāt: il tempo di pronunciare una lettera mossa."},
  {"n":"7 · s07 · ~12 s","t":"Due perle","img":None,"key":"Le stesse mani con il rosario, ora l'allievo tiene il lawḥ accanto.",
   "motion":"Due perle scorrono una dopo l'altra; la seconda scivola più lunga, legata alla prima.","text":"Sul lawḥ: «بَ بَ» si unisce e diventa «بَا» (la fatḥa resta ferma, l'alif si allunga a penna).","voice":"Il madd naturale vale due ḥarakāt, non di più: come «ba ba»."},
  {"n":"8 · s08 · ~18 s","t":"I cinque gradini","img":None,"key":"La scala a chiocciola del minareto vista dal basso, cinque gradini illuminati da una finestrella; l'allievo sul primo.",
   "motion":"L'allievo sale un gradino alla volta (4 pose); la luce sale con lui; polvere nel raggio.","text":"Sui gradini: «الْقَصْرُ» «فُوَيْقَ الْقَصْرِ» «التَّوَسُّطُ» «فُوَيْقَ التَّوَسُّطِ» «الطُّولُ»; il primo resta acceso con «كَالطَّبِيعِيِّ».","voice":"Per gli imām della lettura le misure dei mudūd sono cinque: qaṣr (come il naturale), poco sopra il qaṣr, tawassuṭ, poco sopra, ṭūl."},
  {"n":"9 · s09 · ~14 s","t":"Ascolta: an-Nāziʿāt","img":"k06","key":"Il muṣḥaf aperto sul leggio della puntata 2, il dito dell'allievo sotto la riga.",
   "motion":"Il dito segue; due perle di luce scorrono sotto la parola, in tempo con la voce.","text":"79:10 «يَقُولُونَ أَءِنَّا لَمَرۡدُودُونَ فِي ٱلۡحَافِرَةِ», si accende «لَمَرۡدُودُونَ» (la wāw dopo la dāl).","voice":"Al-Ḥuṣarī recita 79:10 (registrazione vera)."},
  {"n":"10 · s10 · ~12 s","t":"Ascolta: al-Aʿrāf","img":"k12","key":"Il muṣḥaf sulle ginocchia al tramonto (puntata 2).",
   "motion":"La pagina si muove nel vento, la luce scorre sulla riga.","text":"7:23 «قَالَا رَبَّنَا», due alif in «قَالَا», due perle ciascuno.","voice":"Al-Ḥuṣarī recita 7:23 (registrazione vera)."},
  {"n":"11 · s11 · ~10 s","t":"Quiz","img":"k07","key":"L'allievo pensieroso sotto tre bolle di luce (come nella puntata 2).",
   "motion":"Le bolle girano piano; dopo la pausa una si accende.","text":"«حَرَكَتَانِ» «أَرْبَعُ حَرَكَاتٍ» «سِتُّ حَرَكَاتٍ»; si accende «حَرَكَتَانِ».","voice":"Domanda: quanto si allunga il madd naturale?"},
  {"n":"12 · s12 · ~16 s","t":"Troppo lungo","img":"k11","key":"Il fiume al tramonto: l'allievo recita al cielo, il filo dell'aquilone gli scappa e si aggroviglia.",
   "motion":"La voce dell'allievo si allunga, il filo si attorciglia sempre di più; il maestro arriva e lo riavvolge con calma.","text":"87:19 «صُحُفِ إِبۡرَٰهِيمَ وَمُوسَىٰ», con al-Ḥuṣarī; «مُوسَىٰ» si accende con due perle esatte.","voice":"Ultimo versetto di al-Aʿlā: sbagliato allungare il madd naturale oltre la misura, soprattutto alla fine."},
  {"n":"13 · s13 · ~16 s","t":"Quattro errori","img":"k10","key":"Quattro tavole chibi: filo lunghissimo (troppo lungo), filo spezzato (troppo corto), la voce che finisce con un colpo secco (hamza al waqf), il naso che ronza (ghunna).",
   "motion":"Ogni tavola fa la sua gag e si chiude; il maestro scuote la testa sorridendo.","text":"Sotto ogni tavola, una alla volta: «التَّطْوِيلُ فَوْقَ الْحَدِّ», «التَّقْصِيرُ», «خَتْمُهَا بِهَمْزَةٍ», «خَلْطُهَا بِالْغُنَّةِ».","voice":"Attento: allungare oltre il limite, accorciare fino a una ḥaraka, chiudere con una hamza alla pausa, mescolare la ghunna. (nessun audio di Corano sbagliato)"},
  {"n":"14 · s14 · ~10 s","t":"Quiz","img":"k15","key":"L'allievo sulla terrazza con tre lanterne accanto (come nella puntata 2).",
   "motion":"Le lanterne si accendono dopo la pausa.","text":"Sulle lanterne: «ا و ي» / «ن م» / «ء ه»; si accende la prima.","voice":"Domanda: quali sono le lettere del madd?"},
  {"n":"15 · s15 · ~24 s","t":"Il pozzo","img":"k16","key":"Il pozzo alla luna (puntata 2), l'aquilone appoggiato al muretto.",
   "motion":"Il lawḥ lavato, l'inchiostro in nuvole, la luna nell'acqua; il filo dell'aquilone nel vento.","text":"Le quattro cose imparate, una alla volta, poi si sciolgono nell'acqua: «ا و ي», «أَصْلِيٌّ وَفَرْعِيٌّ», «لَا هَمْزَ وَلَا سُكُونَ», «حَرَكَتَانِ».","voice":"Mā shā' Allāh, bravo! Primo… quarto… alla prossima lezione."},
 ],
}

QUESTIONS = [
 {"id":"m1","t":"Gli errori del madd","what":"Inquadratura 13: quattro gag (troppo lungo, troppo corto, hamza alla fine, ghunna). Si possono solo vedere, oppure anche sentire.",
  "why":"Sentirli vuol dire una recitazione sbagliata del Corano: andrebbe registrata da una persona vera come dimostrazione.",
  "opts":[("muto","Solo gag disegnate e la voce che spiega, nessun audio sbagliato",True),("maestro","Li registra il maestro come dimostrazione",False)]},
 {"id":"m2","t":"Quanto fluido","what":"Ogni azione (aquilone, perle, gradini, gag) con 3–4 pose di Codex invece di 2, alternate come nell'animazione anime.",
  "why":"Più pose = movimento più vero e meno «fatto in codice»; costa più immagini da generare (circa 45 invece di 30).",
  "opts":[("4","3–4 pose per azione",True),("2","2 pose, come la v2",False)]},
 {"id":"m3","t":"Quiz nel video","what":"Domanda, pausa di 3 s, la risposta si accende nella scena (bolle, lanterne), come in U0.L2.","why":"Decide il ritmo.",
  "opts":[("si","Sì, come U0.L2",True),("no","No, solo nell'app",False)]},
 {"id":"m4","t":"La voce","what":"Narratore Orus (la voce di U0.L2) fuori campo, oppure il maestro che parla.","why":"Coerenza tra le puntate.",
  "opts":[("orus","Orus fuori campo, come U0.L2",True),("maestro","Il maestro (serve una voce vera)",False)]},
]
