"""Configuração partilhada do pipeline do mercado de agências imobiliárias.

Paths e nomes de ficheiros esperados. Regra do projeto: nunca dados assumidos —
todos os inputs em data/raw/ têm fonte documentada em data/raw/FONTES.md.
"""
from pathlib import Path

# --- Paths ---------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
GRAFICOS = ROOT / "outputs" / "graficos"

for _p in (PROCESSED, GRAFICOS):
    _p.mkdir(parents=True, exist_ok=True)

# --- Ficheiros raw (inputs verificados) ----------------------------------
F_AGENCIAS = RAW / "agencias_redes_2025.csv"        # ranking das grandes redes (2025)
F_INE = RAW / "ine_mercado_2025.csv"                # mercado total (INE 2025, em valor)
F_COMISSOES = RAW / "comissoes_europa.csv"          # comissão de mediação por país (intervalo)
F_PARAMETROS = RAW / "parametros_modelo.csv"        # custo/benefício e modelos

# --- Ficheiros processed (outputs do build_dataset) ----------------------
P_RANKING = PROCESSED / "ranking_agencias.csv"
P_MERCADO = PROCESSED / "mercado_split.csv"
P_CUSTO = PROCESSED / "custo_beneficio.csv"
P_COMISSOES = PROCESSED / "comissoes_europa.csv"
P_MODELOS = PROCESSED / "modelos_comissao.csv"


def parametros() -> dict:
    """Lê parametros_modelo.csv como um dict {parametro: valor (float)}."""
    import csv
    out = {}
    with open(F_PARAMETROS, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            out[row["parametro"]] = float(row["valor"])
    return out
