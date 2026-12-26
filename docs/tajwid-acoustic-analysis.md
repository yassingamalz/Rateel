# Rateel · Analisi acustica della recitazione e verifica del Tajwīd

**Stato** — Studio di fattibilità. I tempi negli esempi sono simulati. Le prestazioni del sistema restano da misurare.

## Obiettivo didattico

Lo studente legge un testo noto. Rateel deve indicare su quale suono esercitarsi, spiegare che cosa ha rilevato e permettere di riascoltare quel punto. Il primo prototipo verifica la durata del **مدّ طبيعي** in esercizi guidati. La seconda prova riguarda la **غنة** di نّ e مّ.

Il testo vocalizzato, la via di trasmissione e la scelta di fermarsi o proseguire determinano la regola attesa. L'audio permette di verificare se la realizzazione è compatibile con quella regola. Due vocali della stessa durata possono appartenere a categorie diverse di madd.

## 1. Dal microfono allo spettrogramma

Conservare il segnale originale per l'analisi. Una schermata senza scala in Hz permette solo osservazioni qualitative. Nell'esempio discusso, tra circa 2,1 e 4,2 secondi si vedono armoniche continue. Potrebbe essere una vocale sostenuta. Per stabilire se si tratti di un madd occorre localizzarla nel testo e controllare i confini fonetici.

- L'asse orizzontale indica il tempo. Quello verticale rappresenta la frequenza. La luminosità indica il livello di energia secondo la scala scelta.
- Le righe sottili regolarmente distanziate sono armoniche. La loro distanza aiuta a stimare la frequenza fondamentale F0. Una curva ascendente può riflettere un cambio di intonazione.
- I formanti sono risonanze visibili nell'inviluppo dello spettro. Per stimare F1 e F2 bisogna seguire le regioni di energia, evitando di confonderle con singole armoniche.
- Una zona diffusa può corrispondere a frizione, rumore ambientale o respiro. Un tratto debole può essere una chiusura consonantica. Controllare sempre il contesto.

Per il prototipo, provare audio mono PCM a 16 kHz, finestre di 25 ms e passo di 10 ms per la trasformata di Fourier a breve termine (STFT). Confrontare finestre più lunghe per le armoniche e più corte per i rilasci. Il passo di 10 ms non garantisce confini precisi a 10 ms.

| Misura | Uso nel sistema | Possibile errore |
| --- | --- | --- |
| Energia RMS e durata | Pause, vocali, chiusure | Il guadagno automatico modifica i livelli |
| F0 e periodicità | Tratti sonori e melodia | Un cambio di nota può avvenire nella stessa vocale |
| F1, F2, F3 | Vocali e contesto articolatorio | I valori cambiano con voce e vocale |
| Centroide e flusso spettrale | Frizione e variazioni rapide | Un colpo sul microfono può sembrare un rilascio |
| Risonanze e attenuazioni nasali | Candidati per la ghunna | Una sola banda non identifica la nasalità |
| Log-Mel o MFCC | Ingresso per classificatori fonetici | Il modello può imparare il microfono o il recitatore |

## 2. Localizzare la regola nella registrazione

1. Selezionare la lettura supportata, inizialmente حفص عن عاصم من طريق الشاطبية. Conservare i segni coranici e associare ogni suono alla posizione nel testo originale.
2. Generare le sequenze fonetiche ammesse in continuità (وصل) e in arresto (وقف). Far revisionare le varianti da un docente.
3. Verificare qualità del segnale, parole omesse e ripetizioni. Un allineatore forzato può assegnare un intervallo anche a un suono mancante.
4. Allineare testo e audio (forced alignment) e confrontare ipotesi alternative. Restituire inizio, fine e confidenza per ciascun segmento.
5. Misurare la caratteristica della regola nel segmento e nelle transizioni vicine. Se il confine è incerto, offrire il riascolto senza assegnare un errore.

### Esempio guidato · إِنَّا أَعْطَيْنَاكَ الْكَوْثَرَ

| Segmento | Tempo simulato | Domanda |
| --- | --- | --- |
| إِ | 0–180 ms | La vocale breve è ben delimitata? |
| نّ | 180–570 ms | La componente nasale dura circa due unità? |
| ا di إِنَّا | 570–1350 ms | In continuità con أَعْطَيْنَاكَ, il madd separato ha una durata ammessa? |
| أَ | 1350–1540 ms | La hamza successiva conferma il confine della vocale? |

Se lo studente si ferma dopo إِنَّا, viene meno il contesto di continuità del مدّ منفصل. Ricalcolare la regola prima di valutare la durata. L'appropriatezza della pausa richiede una verifica didattica separata.

## 3. Misurare il madd in حركات

Stimare il ritmo locale usando più vocali brevi ben allineate e comparabili. Escludere pause, allungamenti e segmenti dubbi. La mediana è una prima ipotesi da confrontare con il giudizio dei docenti. Se il ritmo cambia, aggiornare la stima. Se mancano esempi affidabili, limitarsi a mostrare i millisecondi.

Con 180, 200, 190 e 210 ms la mediana vale 195 ms. La stima è **durata della vocale / durata locale di una حركة**. Per 780 ms si ottengono 4 unità. La misura comprende la vocale lunga una sola volta, senza aggiungere separatamente la fatḥa.

| Regola | Conteggi di riferimento per gli esercizi | Esempio con 195 ms |
| --- | --- | --- |
| المد الطبيعي | 2 | 390 ms |
| المد المتصل in continuità | 4 o 5 | 780 o 975 ms |
| المد المنفصل in continuità | 4 o 5 | 780 o 975 ms |
| المد اللازم | 6 | 1170 ms |
| المد العارض للسكون | 2, 4 o 6 | 390, 780 o 1170 ms |

Configurare le opzioni coerenti con il percorso didattico scelto. I conteggi sono obiettivi distinti. Per esempio, ammettere 2, 4 o 6 non implica accettare qualsiasi durata tra 2 e 6. Calibrare le tolleranze su registrazioni annotate [1].

**Caso di prova** — In قَالَ, 780 ms a questo ritmo suggeriscono un allungamento eccessivo della ā. La stessa misura in إِنَّا أَعْطَيْنَاكَ può essere appropriata per la prima ā in continuità.

> المدّ الطبيعي أطول من المطلوب. جرّب أن تمدّه حركتين.

## 4. Verificare la ghunna

Per إِنَّ e ثُمَّ distinguere la presenza della nasalità dalla durata attesa di due حركات [2]. Confrontare energia nelle basse frequenze, attenuazioni spettrali, periodicità e transizioni verso le vocali adiacenti. Una risonanza vicina a 250–300 Hz è solo un indizio possibile.

Se il tratto nasale è ben identificato e dura 210 ms con ritmo locale di 195 ms, il rapporto è 1,08. Mostrare un suggerimento sulla durata. Se il rilevatore di nasalità è incerto, evitare di dichiarare la ghunna assente.

> الغنة قصيرة. حاول أن تحافظ على صوت الغنة حركتين.

## 5. Altre regole e limiti della misura

| Regola | Esempio | Verifica proposta |
| --- | --- | --- |
| التفخيم والترقيق | سَ / صَ e تَ / طَ | Confrontare l'andamento di F2 e F1 nella stessa vocale e nello stesso parlante. Un calo di F2 può indicare enfasi [3]. |
| القلقلة | أَحَدْ in arresto | Individuare chiusura e rilascio della د. Controllare se segue una vocale piena aggiunta. Un picco isolato è ambiguo. |
| الشدة | دَرَسَ / دَرَّسَ | Confrontare durata e struttura della consonante con esempi dello stesso tipo. Evitare un rapporto fisso di 2 per tutte le lettere. |
| الصفير | س، ص، ز | Analizzare la distribuzione del rumore di frizione, tenendo conto della sonorità e della risposta del microfono. |
| الوقف والابتداء | Fine di parola | Localizzare la pausa. La correttezza del punto di arresto richiede informazioni sul testo. |
| مخارج الحروف | صِرَاطَ | Stimare confusioni fonetiche con esempi annotati. Il microfono non osserva direttamente la posizione della lingua. |

Per نْ e tanwīn analizzare insieme la lettera successiva e il passaggio tra le due articolazioni.

| Contesto in continuità | Regola | Evidenza da cercare |
| --- | --- | --- |
| مِنْ عِلْمٍ | إظهار | ن distinta prima della ع |
| مِنْ شَرِّ | إخفاء | Tratto nasale e transizione verso ش senza una ن pienamente distinta |
| مَنْ يَعْمَلْ | إدغام بغنة | Fusione con ي e nasalità |
| مِنْ رَبِّهِمْ | إدغام بغير غنة | Fusione con ر senza ghunna prolungata |
| مِنْ بَعْدِ | إقلاب | Tratto nasale compatibile con م nascosta prima di ب |

## 6. Prototipo per Rateel

Separare il motore audio dall'interfaccia. Il client registra, evidenzia il segmento e permette di alternare la propria voce e l'esempio del docente. In laboratorio usare Python, SciPy e Librosa per le misure, Praat tramite Parselmouth per l'ispezione fonetica. Valutare PyTorch con XLS-R o wav2vec 2.0 adattati alla recitazione per l'allineamento. Considerare FastAPI per un servizio remoto oppure ONNX Runtime per l'esecuzione locale, dopo prove sui dispositivi.

Per la calibrazione facoltativa registrare بَ بِ بُ, بَا بِي بُو, سَ صَ, تَ طَ, نَ نَّ e مَ مَّ. Usare il profilo per stimare ritmo e variabilità della voce. Mantenere esempi approvati da docenti come riferimento per evitare di normalizzare errori abituali.

Esempio di risposta per un esercizio su قَالَ con dati simulati e decisione illustrativa.

```json
{
  "token": "قَالَ",
  "rule": "madd_tabii",
  "startMs": 220,
  "endMs": 1000,
  "localHarakaMs": 195,
  "estimatedHarakat": 4,
  "allowedHarakat": [2],
  "result": "too_long",
  "feedbackAr": "جرّب أن تمدّ الألف حركتين."
}
```

Prevedere anche un esito `inconclusive` con causa, per esempio rumore, ritmo instabile o allineamento incerto. Evitare percentuali di correttezza prive di calibrazione. Elaborare localmente quando possibile e separare il consenso alla registrazione da quello per il riuso nei dataset.

## 7. Piano di validazione

1. **Durate e pause.** Iniziare con parole isolate. Confrontare i confini automatici con quelli annotati manualmente, poi ripetere la misura in frasi lette a velocità diverse.
2. **Ghunna e shadda.** Raccogliere esempi corretti, brevi, eccessivi e ambigui. Far annotare separatamente qualità del suono e durata da due docenti indipendenti. Documentare i disaccordi.
3. **Articolazione.** Aggiungere qalqala, enfasi e frizione. Per ultime affrontare le fusioni tra lettere e le confusioni di makhraj.
4. **Verifica indipendente.** Separare i recitatori tra addestramento, calibrazione e test. Includere voci, dispositivi, velocità e ambienti diversi. Provare anche parole mai viste, omissioni, ripetizioni e riverbero.

| Domanda | Metrica |
| --- | --- |
| Dove inizia e finisce il suono? | Errore assoluto mediano e 95° percentile dei confini in ms |
| Quanto dura rispetto al ritmo? | Errore assoluto in حركات rispetto alle annotazioni |
| Quante correzioni sono giustificate? | Precisione e richiamo per regola, falsi allarmi sulle letture corrette |
| Quando il sistema si astiene? | Quota di esiti inconcludenti per voce, dispositivo e ambiente |
| Quanto concordano i docenti? | Accordo tra annotatori per classe di errore |

Prima del rilascio concordare con i docenti i limiti accettabili di falsi allarmi e astensioni. Finché una regola non supera la verifica indipendente, offrire misure e riascolto guidato senza penalizzare lo studente.

## Riferimenti e ambito

1. [Penerapan fonetik akustik dalam bacaan mad Alquran](https://etd.repository.ugm.ac.id/penelitian/detail/176682) — Studio delle durate in quattro recitatori. Documenta la variabilità e non convalida la formula proposta per Rateel.
2. [An Introduction to Tajweed](https://d1.islamhouse.com/data/en/ih_books/single2/en-tajweed-sahih-international.pdf#page=34) — Riferimento didattico per la ghunna di نّ e مّ.
3. [El-Halees, Eurospeech 1989](https://www.isca-archive.org/eurospeech_1989/elhalees89_eurospeech.pdf) — Correlati acustici dell'enfasi araba. L'applicabilità alla valutazione del Tajwīd va verificata su recitazioni annotate.
