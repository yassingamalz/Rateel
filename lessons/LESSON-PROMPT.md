# The standard prompt of a lesson (owner, 2026-12-24)
New cloud session on this repository, environment "plainsight" (it has the voice key and the way to Drive). Paste it and change **only the number** in the first line: it is the column N. of `STATUS.md`.

```
Fai il video della LEZIONE 2 di Rateel.

Il numero è quello della colonna «N.» in lessons/STATUS.md: da lì prendi codice e titolo. Lavora partendo dal branch lessons e parlami in italiano, semplice.

PRIMA leggi: lessons/START.md, lessons/LEARNED.md, lessons/README.md, lessons/STORY-RULES.md, lessons/SIGNS.md, il capitolo del libro in lessons/curriculum/sources/, il testo della lezione in lessons/curriculum/content/ e, se esiste già, la cartella della lezione con il suo NOTES.md. Se un pezzo è già pronto o confermato, riparti da lì.

POI procedi in quest'ordine e fermati dove c'è scritto STOP:
1. Dammi subito il link e il codice per collegare ChatGPT (docs/CODEX.md).
2. Storia: un'azione, un oggetto e un percorso solo di questa lezione, presi dal libro. Chiedi suggerimenti anche a ChatGPT. Chi guarda senza audio deve capire la regola. Ogni nome o concetto citato va spiegato: chi, dove, quando, perché interessa a chi impara (STORY-RULES.md punto 4).
3. Elementi E SFONDI dipinti da ChatGPT nello stile dell'intro: cielo, colline, terreno, stanze, pareti e mappe, non solo gli oggetti. Niente disegnato con il codice, tranne scritte, luci e linee che si muovono (LEARNED.md, «Backgrounds»). Mostrami in una sola immagine la storia, gli elementi e un fotogramma vero per ogni luogo, accanto a un fotogramma dell'intro. Le domande, qui e a ogni STOP, in una pagina artefatto con risposte da toccare e consigli (LEARNED.md, «Questions for the owner»), mai in chat. STOP: aspetta il mio ok.
4. Video intero, 25 fotogrammi al secondo, con tutti i suoni: ingresso vero all'inizio (circa 9 secondi: tutte le isole grandi dall'alto, si scende sull'isola dell'unità con tutte le isolette, zoom su quella giusta, si entra nel primo luogo; lessons/engine/entry.py, STORY-RULES.md punto 4), voce Orus con gemini-3.8-flash-tts (lessons/tools/tts_whole.py, LEARNED.md punto 3), recitazione di al-Husary tagliata giusta, natura e suoni leggeri sotto la voce: la voce non si perde mai (tools/under.py) e i sottofondi cambiano un po' da un ambiente all'altro (LEARNED.md punto 4). I sentieri ben collegati, come una strada vera. Niente oggetti sovrapposti o fuori posto, niente scatti. Nei quiz le risposte non toccano mai il loro contenitore (tools/quizfit.py) e una domanda non arriva mai subito dopo la spiegazione della stessa cosa: il posto di ognuna si pensa lezione per lezione e si mostra nella storia, un po' sulla regola e un po' su casi nuovi (LEARNED.md, «Quizzes inside the video»). Emblema di Rateel piccolo in alto a sinistra e alla fine al posto della luna (LEARNED.md).
5. Fai tutti i controlli scritti in LEARNED.md e README.md, compreso il fruscio che Gemini lascia dopo l'ultima parola (tools/burst.py, sulla voce e sempre sulla fine del video finito), poi mandami il video qui e dimmi che cosa devo guardare o ascoltare con attenzione. STOP: aspetta il mio ok.
6. Dopo il mio ok: copertina YouTube con lo standard confermato (modello lessons/U1.L1-al-huruf-al-arabiyya/cover.jpg, parole grandi con «big», istruzioni in fondo a lessons/LEARNED.md): tre scene diverse dipinte da ChatGPT, stesso carattere, stessa luce e stessa posizione delle scritte. Più i testi per YouTube (youtube.md). STOP: scelgo la copertina.
7. Carica su Drive video, copertina e testi nella cartella «Rateel <numero> - <titolo>» (metodo in LEARNED.md) e segna ✅ con il link in lessons/STATUS.md.

REGOLE: ogni lezione è diversa dalle altre, ma con gli stessi colori, segni e shaykh; ogni unità ha il suo segno al centro dopo l’ingresso (unità 1: la costellazione della ض) e gira attorno agli stessi ambienti, con qualcosa di nuovo in ogni lezione (STORY-RULES.md «One unit, one world»). Testo coranico solo da quran.com. Nessuna persona santa disegnata. Nessuna scritta dentro le immagini generate. Niente video dentro git. Niente critic e niente pull request senza il mio ok.
Lavora sul branch video/<numero>-<nome> e fai push spesso; dopo ogni mio ok unisci il lavoro in lessons (ti autorizzo a fare push su questi due branch). Scrivi in LEARNED.md tutto quello che impariamo, così vale per le lezioni dopo.
```

Notes for the session: `video/…` because old branches named `lesson/U0.L2…`, `lesson/U0.L3…`, `10-1`, `10-2` exist and must not be touched. If the point "paths" of `START.md` is still open, do it first in the engine. The plainsight repository (for the Drive script) is added with `add_repo`, read only; without it or its variables, send the files in the chat and say so.
