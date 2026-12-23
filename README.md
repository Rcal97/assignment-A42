# A42 – Composizione locale dei promotori

**Domanda:** il contenuto in GC calcolato su finestre fisse lungo la sequenza distingue i promotori batterici dai non promotori meglio del contenuto in GC globale?

## Gruppo
- Raffaele Calcagno
- Francesco Pirozzi
- Santo Genovese

## Dati
Dataset *Molecular Biology (Promoter Gene Sequences)* dell'UCI Machine Learning Repository: 106 sequenze di DNA di 57 nucleotidi (posizioni da −50 a +7 rispetto al sito di inizio della trascrizione, senza posizione 0), di cui 53 promotori di *Escherichia coli* e 53 non promotori. Secondo la documentazione del dataset, i non promotori sono sottostringhe contigue, in parte sovrapposte, di una sequenza di circa 1500 nucleotidi, e il nome di ciascuno indica la sua posizione nella sequenza; secondo l'articolo che ha introdotto il dataset (Towell, Shavlik & Noordewier, 1990, AAAI-90), si tratta di un frammento del batteriofago T7. Anche alcuni promotori sono correlati tra loro (promotori di operoni dell'RNA ribosomiale e i due promotori del gene *uvrB*).

> Harley, C., Reynolds, R., Noordewier, M. (1990). *Molecular Biology (Promoter Gene Sequences)*. UCI Machine Learning Repository. https://doi.org/10.24432/C5S01D — licenza CC BY 4.0.

I dati **non** sono inclusi nel repository: si scaricano con `data/download_data.py`, che stampa l'impronta SHA-256 dell'archivio scaricato. Valore atteso:

```
56d462fe7e27dfece24dd5033e2c359c604b5675f5ba448eb0a9ceb7284b4eb2
```

## Metodo in breve
- **Contenuto in GC:** (G + C) / (A + C + G + T). Il controllo di qualità verifica che le sequenze contengano solo A, C, G, T; nel dataset non sono presenti basi ambigue.
- **Finestre fisse**, definite prima dell'analisi sulla base degli elementi noti dei promotori di *E. coli*:

  | Finestra | Posizioni | Lunghezza |
  |---|---|---|
  | W1 | −50 … −36 | 15 |
  | W2 | −35 … −30 | 6 |
  | W3 | −29 … −13 | 17 |
  | W4 | −12 … −7 | 6 |
  | W5 | −6 … +7 | 13 |

- **Rappresentazioni confrontate:** A = GC globale (1 variabile); B = GC nelle 5 finestre; C = controllo, GC nelle 5 finestre calcolato su sequenze con nucleotidi rimescolati (stessa composizione globale, posizione distrutta).
- **Classificatore:** regressione logistica preceduta da standardizzazione, in un'unica pipeline addestrata solo sui dati di training di ogni fold.
- **Valutazione:** cross-validation stratificata ripetuta (5 fold × 20 ripetizioni, stesse suddivisioni per A, B e C); metrica: balanced accuracy.
- **Controlli aggiuntivi:** classificatore banale (classe più frequente) e test di permutazione delle etichette (1000 permutazioni).
- **Interpretazione:** coefficienti della regressione logistica della rappresentazione B, raccolti nei 100 modelli della cross-validation (ciascuno addestrato solo sul proprio fold di training).
- **Analisi di sensibilità:** poiché alcune sequenze sono correlate (non promotori sovrapposti; promotori che condividono un tratto identico di almeno 20 nucleotidi), il confronto è ripetuto con una cross-validation stratificata a gruppi (5 fold × 20 ripetizioni) che mantiene sempre nello stesso fold le sequenze correlate; oltre alla balanced accuracy di ogni fold si riporta quella out-of-fold (una per ripetizione).

## Struttura del repository
```
assignment-A42/
├── README.md
├── LICENSE
├── requirements.txt
├── data/
│   └── download_data.py      # scarica ed estrae il dataset in data/raw/
├── notebooks/
│   └── 01_esplorazione_GC.ipynb
├── results/                  # figure e tabelle prodotte dal notebook
└── report.pdf
```

## Come riprodurre i risultati
**Requisiti:** Python 3.12 o superiore (testato con Python 3.14 su Ubuntu/WSL). Le versioni esatte delle librerie sono indicate in `requirements.txt`.

```bash
git clone https://github.com/Rcal97/assignment-A42.git
cd assignment-A42
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

Su Windows (senza WSL) i comandi per l'ambiente sono `python -m venv .venv` e `.venv\Scripts\activate`.

In JupyterLab aprire `notebooks/01_esplorazione_GC.ipynb` ed eseguire **Kernel → Restart Kernel and Run All Cells**. Se i dati non sono presenti, il notebook li scarica automaticamente con `data/download_data.py` (serve una connessione a internet); in alternativa si possono scaricare prima con `python data/download_data.py`. Figure e tabelle vengono salvate in `results/`.

In alternativa, il notebook si può eseguire per intero da riga di comando, senza aprire JupyterLab:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/01_esplorazione_GC.ipynb --ExecutePreprocessor.timeout=600
```

Per consultare i risultati senza installare nulla basta aprire il notebook su GitHub, dove è salvato con tutti gli output.

Con le versioni indicate in `requirements.txt` si ottengono esattamente i numeri della relazione. Con versioni diverse di scikit-learn le suddivisioni della cross-validation a gruppi possono cambiare, e i valori di quell'analisi differire leggermente.

## Risultati
- `results/fig1_profilo_GC.png` – profilo del GC per posizione nelle due classi (media ± 1 errore standard)
- `results/fig2_distribuzioni_GC.png` – distribuzioni del GC globale e per finestra
- `results/fig3_balanced_accuracy_cv.png` – balanced accuracy di A, B e C nei fold di test
- `results/tabella1_balanced_accuracy.csv` – media, deviazione standard, mediana e IQR per rappresentazione
- `results/tabella2_stabilita.csv` – differenze appaiate B − A e B − C
- `results/tabella3_permutazione.csv` – test di permutazione delle etichette
- `results/tabella4_coefficienti.csv` – coefficienti della regressione logistica per finestra (media, deviazione standard, stabilità del segno)
- `results/tabella5_cv_a_gruppi.csv` – analisi di sensibilità con cross-validation a gruppi
- `results/punteggi_cv.csv` – punteggi di tutti i fold (cross-validation principale)
- `results/punteggi_cv_gruppi.csv` – punteggi di tutti i fold (cross-validation a gruppi)
- `results/punteggi_oof_gruppi.csv` – balanced accuracy out-of-fold per ripetizione (cross-validation a gruppi)

La discussione completa è in `report.pdf`.

## Licenza
Il codice è distribuito con licenza MIT (vedi `LICENSE`). Il dataset appartiene ai rispettivi autori ed è distribuito dall'UCI Machine Learning Repository con licenza CC BY 4.0.
