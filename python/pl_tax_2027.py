#!/usr/bin/env python3
"""
PLIK: python/pl_tax_2027.py
CO ROBI: Lekki, bez-zaleznosciowy kalkulator porownawczy Skala vs Liniowy vs Ryczalt 2027
         dla polskich JDG oparty na oficjalnym zbiorze data/parametry-pl-2027.json (DataRadar24).
JAK ODPALIC: python python/pl_tax_2027.py
WEJSCIE: data/parametry-pl-2027.json
WYJSCIE: Wyniki testow jednostkowych oraz tabela porownawcza netto/mc na stdout.
ZALEZNOSCI: Python 3.10+ (stdlib)
PULAPKI: Dla ryczaltu uzywa referencyjnych progow zdrowotnej 2026 do czasu komunikatu GUS za IV kw. 2026.
"""
from __future__ import annotations

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "parametry-pl-2027.json"


def load_params() -> dict:
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def compare_jdg_2027(monthly_revenue_pln: float, monthly_costs_pln: float = 0.0, ryczalt_rate: float = 0.12) -> dict[str, float]:
    params = load_params()
    dz = params["zusJdg2027"]["duzyZus"]
    hc = params["zusJdg2027"]["healthContributionMinPln"]
    tax = params["taxThresholds2027"]

    rev_y = monthly_revenue_pln * 12.0
    cost_y = monthly_costs_pln * 12.0
    spol_y = (dz["totalWithSicknessPln"] - dz["funduszPracyPln"]) * 12.0
    zus_y = dz["totalWithSicknessPln"] * 12.0
    min_zdr_y = hc["january2027Pln"] + hc["februaryToDecember2027Pln"] * 11.0

    # Skala podatkowa 12% / 32%
    inc_s = max(0.0, rev_y - cost_y - zus_y)
    zdr_s = max(min_zdr_y, inc_s * 0.09)
    pit_s = max(0.0, min(inc_s, tax["pitFirstBracketLimitPln"]) * 0.12 - 3600.0) + max(0.0, inc_s - tax["pitFirstBracketLimitPln"]) * 0.32
    net_s = (rev_y - cost_y - zus_y - zdr_s - pit_s) / 12.0

    # Podatek liniowy 19% (limit odliczenia zdrowotnej 15 100 zl w 2027 r.)
    inc_l = max(0.0, rev_y - cost_y - zus_y)
    zdr_l = max(min_zdr_y, inc_l * 0.049)
    ded_l = min(zdr_l, float(tax.get("linearHealthDeductionLimitPln", 15100.0)))
    pit_l = max(0.0, (inc_l - ded_l) * 0.19)
    net_l = (rev_y - cost_y - zus_y - zdr_l - pit_l) / 12.0

    # Ryczalt ewidencjonowany (referencyjne progi zdrowotnej do czasu komunikatu GUS)
    zdr_rm = 498.35 if rev_y <= 60000.0 else (830.58 if rev_y <= 300000.0 else 1495.04)
    zdr_ry = zdr_rm * 12.0
    base_r = max(0.0, rev_y - spol_y - 0.5 * zdr_ry)
    pit_r = base_r * ryczalt_rate
    net_r = (rev_y - cost_y - zus_y - zdr_ry - pit_r) / 12.0

    return {
        "skala_net_monthly_pln": round(net_s, 2),
        "liniowy_net_monthly_pln": round(net_l, 2),
        "ryczalt_net_monthly_pln": round(net_r, 2),
    }


if __name__ == "__main__":
    res = compare_jdg_2027(16000.0, 0.0, 0.12)
    assert res["ryczalt_net_monthly_pln"] > res["liniowy_net_monthly_pln"] > res["skala_net_monthly_pln"], res
    print("PL_TAX_2027_SELF_TEST_OK:", res)
