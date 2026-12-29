-- mart_trend_tributarie.sql — Trend entrate tributarie vs extra-tributarie
-- Domanda civica: quanto pesano le entrate tributarie rispetto al totale?
-- Titolo I = Entrate tributarie; Titolo II = Entrate extra-tributarie.
-- Titoli III (alienazioni/riscossione crediti) e IV (accensione prestiti)
-- confluiscono in altre_entrate_*: tributarie + extra_tributarie + altre_entrate = totale.

WITH base AS (
    SELECT
        esercizio_finanziario AS anno,
        SUM(CASE WHEN codice_titolo = '1' THEN previsioni_definitive_cp ELSE 0 END)
            AS tributarie_cp,
        SUM(CASE WHEN codice_titolo = '1' THEN previsioni_definitive_cs ELSE 0 END)
            AS tributarie_cs,
        SUM(CASE WHEN codice_titolo = '2' THEN previsioni_definitive_cp ELSE 0 END)
            AS extra_tributarie_cp,
        SUM(CASE WHEN codice_titolo = '2' THEN previsioni_definitive_cs ELSE 0 END)
            AS extra_tributarie_cs,
        SUM(CASE WHEN codice_titolo NOT IN ('1', '2') THEN previsioni_definitive_cp ELSE 0 END)
            AS altre_entrate_cp,
        SUM(CASE WHEN codice_titolo NOT IN ('1', '2') THEN previsioni_definitive_cs ELSE 0 END)
            AS altre_entrate_cs,
        SUM(previsioni_definitive_cp) AS totale_cp,
        SUM(previsioni_definitive_cs) AS totale_cs
    FROM clean_input
    WHERE esercizio_finanziario BETWEEN 2008 AND 2025
      AND codice_titolo IS NOT NULL
      AND codice_tipologia IS NOT NULL
    GROUP BY 1
)
SELECT
    anno,
    tributarie_cp,
    tributarie_cs,
    totale_cp,
    totale_cs,
    CASE WHEN totale_cp = 0 THEN NULL
         ELSE ROUND(tributarie_cp / totale_cp, 4)
    END AS quota_tributarie_cp,
    CASE WHEN totale_cs = 0 THEN NULL
         ELSE ROUND(tributarie_cs / totale_cs, 4)
    END AS quota_tributarie_cs,
    extra_tributarie_cp,
    extra_tributarie_cs,
    altre_entrate_cp,
    altre_entrate_cs
FROM base
ORDER BY anno
