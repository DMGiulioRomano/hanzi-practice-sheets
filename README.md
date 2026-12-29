# 田字格 Tianzi Grid Generator

> **Repo archiviato.** Non è più sviluppato: l'ho sostituito con i fogli del mio repo `cinese`, che è privato. Il codice resta qui da consultare e funziona come descritto sotto.

Genera fogli di pratica per caratteri cinesi (田字格) in PDF, pronti per la stampa.

Ogni riga corrisponde a un carattere: la prima cella mostra la pronuncia pinyin, la seconda il carattere di riferimento, le restanti sono celle vuote con le linee guida (croce + diagonali) per esercitarsi. Il PDF è multi-pagina: se i caratteri nel file di testo sono più di quanti ne entrano in una pagina, vengono distribuiti automaticamente sui fogli successivi.

## Setup

Richiede Python 3:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Utilizzo

1. Scrivi i caratteri che vuoi praticare in `caratteri.txt`, uno per riga:

```
我
你
他
是
```

2. Esegui:

```bash
python tianzi_grid.py
```

Genera `tianzi_grid.pdf` nella stessa cartella.

## Personalizzazione

Modifica la chiamata in fondo a `tianzi_grid.py`:

```python
create_tianzi_pdf(pdf_path, chars,
    page_size=A4,        # A4, A5, LETTER, ecc. (da reportlab.lib.pagesizes)
    cell_size=1.5*cm,    # dimensione di ogni cella
    char_scale=0.7,      # dimensione del carattere cinese rispetto alla cella
    dash_color=(0.7, 0.7, 0.7),  # colore linee guida (0=nero, 1=bianco)
    title="田字格練習",
    subtitle="Nome: ___________________  Data: ___________",
)
```

Colonne e righe per pagina si calcolano automaticamente in base a `page_size` e `cell_size` — non vanno impostati a mano.

## Dipendenze

- `reportlab` — generazione PDF
- `pypinyin` — conversione automatica carattere → pinyin

## Font

Il pinyin usa **Arial Unicode** (incluso in macOS). I caratteri cinesi usano **MKai PRC** se presente in `/Library/Fonts/`, altrimenti Songti o PingFang come fallback.
