# Note tecniche — bdap-entrate-stato

## Fonte e perimetro

- MEF — RGS · BDAP, serie storica delle entrate dello Stato per Titolo, Natura,
  Tipologia e Provento (`http_file`, CSV `;` cp1252, riga di intestazione saltata).
- Unità: **previsioni definitive**, competenza (`_cp`) e cassa (`_cs`).
- Copertura del dataset: `time_coverage` 2008-2025; gli SQL dei mart filtrano
  `esercizio_finanziario BETWEEN 2008 AND 2025` (range cablato nel mart, non
  guidato da `dataset.years`).

## Mart

| Mart | Grano | Forma | Note |
|---|---|---|---|
| `mart_entrate_anno` | anno | serie | totali CP/CS e variazione % annua (`var_pct_*`, NULL sul primo anno) |
| `mart_entrate_titolo_natura_anno` | anno × codice_titolo × codice_natura | composizione | `totale_cp`/`totale_cs` per titolo/natura; `titolo_breve` è la label senza prefisso `TITOLO … - `; `quota_cp`/`quota_cs` sono frazioni 0–1, non percentuali nonostante il nome |
| `mart_trend_tributarie` | anno | serie | nome storico: è una serie per anno (non un growth); `tributarie_cp/cs` = Titolo I, `extra_tributarie_cp/cs` = Titolo II, `altre_entrate_cp/cs` = Titoli III+IV; quote 0–1 calcolate sul totale. Quadratura: `tributarie + extra_tributarie + altre_entrate = totale` (CP/CS) |

Caveat:
- `mart_entrate_titolo_natura_anno` filtra `codice_titolo`, `codice_natura`,
  `codice_tipologia` non nulli: la composizione non copre eventuali righe senza
  classificazione.
- I totali CP/CS sono in euro; la scheda Explorer usa `entrate_totali_cp` e
  `totale_cp` (con `normalize` per le quote).
- `mart_trend_tributarie`: il `totale_cp/cs` include tutti i Titoli (I–IV), non
  solo tributarie + extra-tributarie; i Titoli III (alienazioni/riscossione
  crediti) e IV (accensione prestiti) sono in `altre_entrate_cp/cs`.
- Nessuna colonna di codice territoriale: dataset nazionale (non usare per mappe).
