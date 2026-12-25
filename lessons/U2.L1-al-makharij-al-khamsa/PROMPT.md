# The prompt of lesson 9 (2026-12-25)
New cloud session on this repository, environment "plainsight". Paste the block as it is.

```
Fai il video della LEZIONE 9 di Rateel: U2.L1 «الْمَخَارِجُ الْعَامَّةُ الْخَمْسَةُ». È la prima lezione dell'unità 2, «مَخَارِجُ الْحُرُوفِ».

Parti dal branch lessons, lavora sul branch video/09-al-makharij-al-khamsa e parlami in italiano, semplice.

All'inizio dammi subito il link e il codice per ChatGPT, e ricordami in due righe lo «stop del canale» (lessons/START.md: personalizzare il canale e iniziare gli Shorts, al più tardi dopo la lezione 10, cioè la prossima). Poi vai avanti con il video, se non ti dico altro.

PRIMA leggi: lessons/START.md, lessons/LESSON-PROMPT.md, lessons/ORGANS.md, lessons/LEARNED.md, lessons/README.md, lessons/STORY-RULES.md, lessons/PLACES.md, lessons/SIGNS.md, il libro in lessons/curriculum/sources/06-makharij-al-huruf.md, il testo in lessons/curriculum/content/U2.L1.json. I modelli da guardare sono le lezioni 07 e 08, approvate: lessons/U1.L2-ada-an-nutq/ e lessons/U1.L3-huduth-as-sawt/ (lesson.py, scenes.py, NOTES.md, cover.jpg). La lezione 08 mi è piaciuta molto, anche la chiusura.

Segui i passi e le regole di LESSON-PROMPT.md, con tutti i suoi STOP. Per questa lezione contano soprattutto queste cose:

1. COMINCIA UN'UNITÀ NUOVA. La lezione 8 è finita con la luce che sveglia l'isola dell'unità 2 (engine/unitend.py): l'ingresso riparte da lì.
- entry.py style="map": le isole delle unità 0 e 1 sono già accese dal primo secondo, la luce va solo in avanti fino all'isola delle sorgenti e alla prima delle sue SEI isolette (le lezioni da 9 a 14), una per lezione, ognuna con il suo oggetto dipinto. Non torna mai indietro. Sono la base di tutta l'unità: fammeli vedere tutti e sei prima;
- il segno nel cielo dell'unità 2: proponimi una costellazione nuova, guardando SIGNS.md. Resta uguale in tutte e sei le lezioni;
- il luogo: la valle con le sue sorgenti (PLACES.md, «ogni lettera nasce dalla sua sorgente»). Ambienti nuovi, stesso stile: niente cortili, banco del ramaio o specchio;
- restano uguali: la testa dipinta (stile 2: engine/organs.py e headpaint.py), la voce, lo shaykh, i quiz con i contenitori, la chiusura con gli oggetti e l'emblema, i suoni diversi per ogni luogo a circa 30 dB sotto la voce.

2. È UNA MAPPA, NON UN ELENCO. Questa lezione fa vedere i cinque luoghi tutti insieme: الجوف، الحلق، اللسان، الشفتان، الخيشوم. Il punto preciso di ogni lettera arriva nelle lezioni 10-14: qui non anticiparlo. Trova un filo unico, e fai in modo che alla fine chi guarda sappia indicare i cinque posti sulla testa. Un'idea da valutare, non un obbligo: cinque sorgenti nella valle, ognuna ritrovata nella testa, come nella lezione 8 l'attrezzo stava accanto alla bocca. Dimmi se ne hai una migliore. Gli organi già visti nella lezione 7 si richiamano in una frase. Le parole difficili (مخرج، الجوف، الخيشوم، الغنة) si spiegano la prima volta che si sentono. Se supera circa 6 minuti dimmelo nella storia e proponi che cosa accorciare.

3. DI' PERCHÉ, con la fonte: perché le lettere di madd si danno a tutto il الجوف e le altre a un punto preciso (libro p. 96); perché و e ي sono in due posti, con il madd e senza (p. 96); perché la غنة accompagna sempre ن e م (pp. 112, 122, 123). Il libro parla di cinque zone e non dice «17 مخرجًا»: se lo vuoi usare, dimmelo prima con una fonte.

4. GLI ORGANI SI MUOVONO IN MODO NATURALE E DEL TUTTO CORRETTO, e insieme alla voce (ORGANS.md). Per ogni luogo scegli una sola lettera d'esempio, quella che si vede meglio, e proponimela. Attenzione:
- le posizioni nuove si controllano sul libro e con poses.py prima di usarle;
- quando si parla di madd o di vocali il naso non si accende mai; si accende solo con ن e م;
- le parti si toccano o si staccano nel fotogramma in cui si sente la lettera, letto sull'onda.
Usa check.py, poses.py e sync.py della lezione 8. Guarda tutto il video una volta solo per il SIGNIFICATO di quello che è acceso: i controlli da soli non lo vedono. Se di una cosa non sei sicuro cerca una fonte e scrivila in NOTES.md; se resta un dubbio, dimmelo: non inventare.

5. PRIMA DEL VIDEO, UNA PROVA DEL MOVIMENTO, insieme a storia ed elementi: pochi secondi con la voce, le cinque lettere d'esempio, una per luogo. STOP: aspetta il mio ok.

6. LA RECITAZIONE: النَّاس 114:1, dove ci sono lettere di tutti e cinque i luoghi (p. es. و in أَعُوذُ, ع, ق, ب, نّ). Falla vedere: a ogni lettera si accende il suo posto. Nei quiz casi nuovi, mai la domanda subito dopo la sua spiegazione.

ORDINE E STOP: link e codice per ChatGPT → storia, ingresso con le sei isolette, segno, elementi, sfondi e prova del movimento, STOP → video intero e tutti i controlli, STOP → tre copertine (modelli: cover.jpg delle lezioni 7 e 8, oggetto grande e chiaro, scena mai usata prima) e testi, con il giorno e l'ora che proponi, STOP → Drive nella cartella «Rateel 09 - المخارج العامة الخمسة» → YouTube: upload PRIVATO (lessons/tools/youtube.py, nella scheda position 10), poi «schedule» in un giorno dopo la lezione 8 (31 dicembre 2026, ore 17:00 italiane), solo dopo il mio ok su copertina, giorno e ora → STATUS.md con link, data del mio ok in «Approvato» e data di uscita. Se le lezioni 7 (dal 28 dicembre) e 8 (dal 31 dicembre) sono già pubbliche, metti il loro primo commento (youtube.py comment U1.L2-ada-an-nutq e youtube.py comment U1.L3-huduth-as-sawt). Alla fine dammi il prompt per la lezione 10.

REGOLE: testo coranico solo da quran.com. Nessuna persona santa disegnata. Nessuna scritta dentro le immagini generate. Niente video dentro git. Niente critic e niente pull request senza il mio ok. Le domande in una pagina con risposte da toccare e il tuo consiglio.
Fai push spesso sul branch video/09-al-makharij-al-khamsa; dopo ogni mio ok unisci in lessons: ti autorizzo a fare push su questi due branch. Scrivi in LEARNED.md e ORGANS.md quello che impariamo.
```
