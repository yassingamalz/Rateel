# The prompt of lesson 10 (2026-12-25)
New cloud session on this repository, environment "plainsight". Paste the block as it is.

```
Fai il video della LEZIONE 10 di Rateel: U2.L2 «مَخْرَجُ الْجَوْفِ». È la seconda lezione dell'unità 2, «مَخَارِجُ الْحُرُوفِ».

Parti dal branch lessons, lavora sul branch video/10-makhraj-al-jawf e parlami in italiano, semplice.

All'inizio:
- dammi subito il link e il codice per ChatGPT;
- ricordami in due righe lo «stop del canale» (lessons/START.md): dopo QUESTA lezione i video si fermano per personalizzare il canale e iniziare gli Shorts;
- se le lezioni 7 (dal 28 dicembre 2026), 8 (dal 31 dicembre 2026) e 9 (dal 4 gennaio 2027), tutte dalle 17:00 ora italiana, sono già pubbliche e senza primo commento, mettilo con lessons/tools/youtube.py comment (U1.L2-ada-an-nutq, U1.L3-huduth-as-sawt, U2.L1-al-makharij-al-khamsa).
Poi vai avanti con il video, se non ti dico altro.

PRIMA leggi: lessons/START.md, lessons/LESSON-PROMPT.md, lessons/ORGANS.md, lessons/LEARNED.md, lessons/README.md, lessons/STORY-RULES.md, lessons/PLACES.md, lessons/SIGNS.md, il libro in lessons/curriculum/sources/06-makharij-al-huruf.md (pp. 93-96, 103-105, 120) e 05-aada-al-nutq.md (pp. 88-91), il testo in lessons/curriculum/content/U2.L2.json. Il modello da guardare è la lezione 09, approvata: lessons/U2.L1-al-makharij-al-khamsa/ (lesson.py, scenes.py, voce.py, check.py, sync.py, salti.py, NOTES.md, copertina).

Segui i passi e le regole di LESSON-PROMPT.md, con tutti i suoi STOP. Per questa lezione contano soprattutto queste cose:

1. L'UNITÀ CONTINUA, non ricomincia.
- Ingresso: la prima isoletta è già accesa, la luce va sulle pietre fino alla seconda, quella del canale (entry.py, dalla seconda lezione di un'unità in poi). Non torna mai indietro.
- Il segno è lo stesso: le cinque colombe bianche (SIGNS.md).
- Il luogo è la stessa valle, ma con qualcosa di nuovo: qui siamo al canale, da vicino. Proponimi tu che cosa cambia (ora del giorno, che cosa c'è intorno all'acqua).
- Restano uguali: la testa dipinta, la voce, lo shaykh, i quiz con i contenitori, la chiusura con gli oggetti e l'emblema, i suoni diversi per ogni luogo a circa 30 dB sotto la voce.

2. LA CAMERA PIÙ LENTA. Nella lezione 9 il passaggio da una sorgente all'altra era un po' troppo veloce: da adesso ogni passaggio da un luogo all'altro dura chiaramente di più, con lo spazio già previsto nelle pause della voce.

3. NON RIPETERE LA LEZIONE 9. Lì si è già detto che cos'è il الجوف, che le tre lettere di madd vengono da lì, perché (أقل انضغاطًا), e che و e ي hanno due posti. Qui si richiama in una frase e si va più a fondo. Il testo in U2.L2.json è vecchio e ripete: riscrivilo. Il cuore della lezione è: una sola strada aperta, TRE forme della bocca (libro p. 96):
- الألف: la lingua a riposo;
- الياء: si alza il mezzo della lingua;
- الواو: si alza il fondo della lingua e le labbra si arrotondano.
Trova un filo unico. Un'idea da valutare, non un obbligo: la stessa acqua nello stesso canale che cambia forma tre volte. Dimmi se ne hai una migliore. Se supera circa 6 minuti dimmelo nella storia e proponi che cosa accorciare.

4. DI' PERCHÉ, con la fonte. Aperto da prima: «perché l'alif è sempre sakin» (STORY-RULES.md e BACKLOG.md): è un ragionamento nostro, non del libro. Cerca una fonte di tajwid; se non la trovi, dimmelo e non lo diciamo. Le parole difficili si spiegano la prima volta che si sentono. Non parlare di quanto si allunga il madd: arriva nell'unità 6.

5. GLI ORGANI SI MUOVONO IN MODO NATURALE E DEL TUTTO CORRETTO, e insieme alla voce (ORGANS.md). Qui contano le tre posizioni di آ, إِي, أُو e il passaggio lento dall'una all'altra: riguardale sul libro e con poses.py, anche se esistono già.
- Durante il madd e le vocali il naso non si accende mai, e il velo resta alzato.
- La differenza tra madd e non madd (و, ي) si vede bene: strada aperta contro strada stretta.
- La lettera scritta comincia a cambiare circa 0,4 secondi prima del suono; la bocca non torna a riposo finché la lettera è sullo schermo.
Usa check.py, poses.py, sync.py e salti.py della lezione 9. Guarda tutto il video una volta solo per il SIGNIFICATO di quello che è acceso: i controlli da soli non lo vedono. Se di una cosa non sei sicuro cerca una fonte e scrivila in NOTES.md; se resta un dubbio, dimmelo: non inventare.

6. PRIMA DEL VIDEO, UNA PROVA DEL MOVIMENTO, insieme a storia ed elementi: pochi secondi con la voce, آ, إِي, أُو e una و e una ي senza madd. STOP: aspetta il mio ok.

7. LA RECITAZIONE: النَّاس 114:5, dove ci sono tutte e tre le lettere di madd, e الفاتحة 1:5 per confrontare la ي con il madd e senza. Falle vedere sulla testa. Se in 114:5 una parola ha un caso che non abbiamo ancora spiegato, dimmelo. Nei quiz casi nuovi (non ح e non يَوْم, già usati), mai la domanda subito dopo la sua spiegazione. Alla fine chi guarda prova da solo: vede la forma della bocca senza suono e dice quale lettera è.

ORDINE E STOP: link e codice per ChatGPT → storia, ingresso, elementi, sfondi e prova del movimento, STOP → video intero e tutti i controlli, STOP → tre copertine (modelli: cover.jpg delle lezioni 8 e 9, oggetto grande e chiaro, scena mai usata prima; con il nome dell'unità sotto il titolo, come nella lezione 9: tools/cover.py) e testi, con il giorno e l'ora che proponi, STOP → Drive nella cartella «Rateel 10 - مخرج الجوف» → YouTube: upload PRIVATO (lessons/tools/youtube.py, nella scheda position 11), poi «schedule» in un giorno dopo la lezione 9 (4 gennaio 2027, ore 17:00 italiane; proponi giovedì 7 gennaio alla stessa ora), solo dopo il mio ok su copertina, giorno e ora → STATUS.md con link, data del mio ok in «Approvato» e data di uscita. Alla fine NON passare alla lezione 11: prima lo stop del canale. Dammi il prompt per quella sessione.

REGOLE: testo coranico solo da quran.com. Nessuna persona santa disegnata. Nessuna scritta dentro le immagini generate. Niente video dentro git. Niente critic e niente pull request senza il mio ok. Le domande in una pagina con risposte da toccare e il tuo consiglio.
Fai push spesso sul branch video/10-makhraj-al-jawf; dopo ogni mio ok unisci in lessons: ti autorizzo a fare push su questi due branch. Scrivi in LEARNED.md e ORGANS.md quello che impariamo.
```
