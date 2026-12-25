# The prompt of lesson 8 (2026-12-25)
New cloud session on this repository, environment "plainsight". Paste the block as it is.

```
Fai il video della LEZIONE 8 di Rateel: U1.L3 «كَيْفِيَّةُ حُدُوثِ الصَّوْتِ وَالْحَرْفِ». È la terza e ultima lezione dell'unità 1.

Parti dal branch lessons, lavora sul branch video/08-huduth-as-sawt e parlami in italiano, semplice.

All'inizio ricordami in due righe lo «stop del canale» (lessons/START.md: personalizzare il canale e iniziare gli Shorts, al più tardi dopo la lezione 10). Poi vai avanti con il video, se non ti dico altro.

PRIMA leggi: lessons/START.md, lessons/LESSON-PROMPT.md, lessons/ORGANS.md, lessons/LEARNED.md, lessons/README.md, lessons/STORY-RULES.md, lessons/SIGNS.md, il libro in lessons/curriculum/sources/05-aada-al-nutq.md (pagine 80-91), il testo in lessons/curriculum/content/U1.L3.json. I modelli da guardare sono le lezioni 06 e 07, approvate: lessons/U1.L1-al-huruf-al-arabiyya/ e lessons/U1.L2-ada-an-nutq/ (lesson.py, scenes.py, NOTES.md, cover.jpg).

Segui i passi e le regole di LESSON-PROMPT.md, con tutti i suoi STOP. Per questa lezione contano soprattutto queste cose:

1. RESTA NELL'UNITÀ 1. Tieni quello che è stato approvato nelle lezioni 6 e 7:
- ingresso con entry.py style="map", lezione terza: l'isola dell'unità e le prime DUE isolette sono già accese dal primo secondo; la luce parte dalla seconda, va sui puntini solo in avanti e arriva alla terza. Non torna mai indietro;
- stesso segno nel cielo (la costellazione della ض), che diventa il titolo;
- ambienti vicini a quelli delle lezioni 6 e 7, ma con qualcosa di nuovo: un'altra ora, un altro angolo, un altro oggetto, un'altra storia. Non rifare lo specchio;
- la stessa testa dipinta (stile 2: lessons/engine/organs.py e headpaint.py). Non disegnarne un'altra;
- stessa voce, stesso shaykh, stessi quiz con i contenitori, stessa chiusura con gli oggetti della lezione e l'emblema;
- suoni diversi per ogni luogo, leggeri ma che si sentono, circa 30 dB sotto la voce.
È l'ultima dell'unità: nella chiusura fai sentire che l'unità è finita, e proponimi come.

2. GLI ORGANI SI MUOVONO IN MODO NATURALE E DEL TUTTO CORRETTO, e insieme alla voce (ORGANS.md). In questa lezione il movimento È la regola:
- مْ: le labbra si toccano (التصادم); مَ: si staccano (التباعد), e la bocca prende la forma della vocale;
- ا, و, ي: vibrano le corde vocali e la bocca prende la sua forma;
- le parti si toccano o si staccano nel fotogramma in cui si sente la lettera, letto sull'onda della registrazione.
Usa i controlli della lezione 7: check.py, poses.py, sync.py. Se di una cosa non sei sicuro cerca una fonte e scrivila in NOTES.md; se resta un dubbio, dimmelo: non inventare.

3. PRIMA DEL VIDEO, UNA PROVA DEL MOVIMENTO, insieme a storia ed elementi: pochi secondi con la voce, مْ → مَ → ا → و → ي. STOP: aspetta il mio ok.

4. SPIEGA IL SUONO CON COSE CHE SI VEDONO. Che cos'è il suono (l'aria che trema), i modi in cui nasce nella natura (due corpi che si urtano, che si staccano, uno che vibra, uno ruvido che striscia), poi il passaggio alla lettera: suono + un punto d'appoggio, reale (la د) o solo stimato (la ا di allungamento). Chi guarda senza audio deve capire. Non ripetere la lezione 7: gli organi già visti si richiamano in una frase. Le parole difficili (تخلخل، ذبذبة، مقطع، محقق، مقدّر) si spiegano la prima volta che si sentono. Non deve sembrare un elenco: un filo unico dall'inizio alla fine. Se supera circa 6 minuti dimmelo nella storia e proponi che cosa accorciare.

ORDINE E STOP: link e codice per ChatGPT → storia, elementi, sfondi e prova del movimento, STOP → video intero e tutti i controlli, STOP → tre copertine (modelli: cover.jpg delle lezioni 6 e 7, oggetto grande e chiaro, scena mai usata prima) e testi, STOP → Drive nella cartella «Rateel 08 - كيفية حدوث الصوت والحرف» → YouTube: upload PRIVATO (lessons/tools/youtube.py, nella scheda position 9), poi «schedule» in un giorno dopo la lezione 7 (28 dicembre 2026, ore 17:00 italiane): proponimi giorno e ora insieme alle copertine, e programma solo dopo il mio ok → STATUS.md con link, data del mio ok in «Approvato» e data di uscita. Se la lezione 7 è già pubblica, metti il suo primo commento (youtube.py comment U1.L2-ada-an-nutq). Alla fine dammi il comando per la lezione 9.

REGOLE: testo coranico solo da quran.com. Nessuna persona santa disegnata. Nessuna scritta dentro le immagini generate. Niente video dentro git. Niente critic e niente pull request senza il mio ok. Le domande in una pagina con risposte da toccare e il tuo consiglio.
Fai push spesso sul branch video/08-huduth-as-sawt; dopo ogni mio ok unisci in lessons: ti autorizzo a fare push su questi due branch. Scrivi in LEARNED.md e ORGANS.md quello che impariamo.
```
