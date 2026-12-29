"""Contratto del mart ``mart_trend_tributarie``.

Regressione 2026-12-29: il mart sommava i Titoli I+II nelle entrate
tributarie e chiamava ``extra_tributarie`` tutto il resto (Titoli II+III+IV).
"""

from __future__ import annotations

from pathlib import Path

import duckdb
import pytest

SQL_PATH = (
    Path(__file__).resolve().parents[1]
    / "datasets"
    / "bdap-entrate-stato"
    / "sql"
    / "mart_trend_tributarie.sql"
)


@pytest.mark.contract
def test_mart_trend_tributarie_separa_i_titoli_e_quadra_sul_totale() -> None:
    con = duckdb.connect()
    con.execute(
        """
        CREATE TABLE clean_input AS
        SELECT * FROM (VALUES
            (2025, '1', '1', 100.0, 80.0),
            (2025, '1', '2', 20.0, 10.0),
            (2025, '2', '1', 30.0, 25.0),
            (2025, '2', '2', 10.0, 5.0),
            (2025, '3', '1', 5.0, 4.0),
            (2025, '4', '1', 20.0, 15.0),
            (2024, '1', '1', 50.0, 50.0)
        ) v(
            esercizio_finanziario, codice_titolo, codice_tipologia,
            previsioni_definitive_cp, previsioni_definitive_cs
        )
        """
    )
    sql = SQL_PATH.read_text(encoding="utf-8")
    rows = con.execute(sql).fetchall()
    cols = [d[0] for d in con.description]
    con.close()

    by_year = {row[cols.index("anno")]: dict(zip(cols, row)) for row in rows}
    r = by_year[2025]
    assert r["tributarie_cp"] == 120.0
    assert r["tributarie_cs"] == 90.0
    assert r["extra_tributarie_cp"] == 40.0
    assert r["extra_tributarie_cs"] == 30.0
    assert r["altre_entrate_cp"] == 25.0
    assert r["altre_entrate_cs"] == 19.0
    assert r["totale_cp"] == 185.0
    assert r["totale_cs"] == 139.0
    assert r["quota_tributarie_cp"] == 0.6486
    assert r["quota_tributarie_cs"] == 0.6475
    assert (
        r["tributarie_cp"] + r["extra_tributarie_cp"] + r["altre_entrate_cp"]
        == r["totale_cp"]
    )
    assert (
        r["tributarie_cs"] + r["extra_tributarie_cs"] + r["altre_entrate_cs"]
        == r["totale_cs"]
    )
    assert by_year[2024]["tributarie_cp"] == 50.0
