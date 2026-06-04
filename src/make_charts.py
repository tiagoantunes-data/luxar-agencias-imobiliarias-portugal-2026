"""Gráficos PNG alta resolução, fundo branco — um por pergunta da narrativa.

1) Quem mais vende em Portugal?            -> 01_ranking_agencias.png
2) Quantas vendas acontecem sem agência?   -> 02_mercado_sem_agencia.png
3) Vale a pena usar imobiliária?           -> 03_vale_a_pena.png
4) A comissão é justa? (Europa)            -> 04_comissoes_europa.png
5) Que alternativas ao modelo de 5%?       -> 05_alternativas_modelo.png

Corre:  python src/make_charts.py   (depois de build_dataset.py)
"""
from __future__ import annotations

import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd

import config as cfg

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
})
AZUL = "#1f5f8b"
AZUL_CLARO = "#9cc3dd"
LARANJA = "#e8743b"
VERMELHO = "#c0392b"
CINZA = "#b9b9b9"
DPI = 200

_milhar = FuncFormatter(lambda v, _: f"{int(v):,}".replace(",", "."))
_euro = FuncFormatter(lambda v, _: f"{int(v):,}".replace(",", ".") + " €")


def _guardar(fig, nome):
    fig.tight_layout()
    fig.savefig(cfg.GRAFICOS / nome, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  gravado: outputs/graficos/{nome}")


def _fonte(fig, texto):
    fig.text(0.01, 0.005, texto, fontsize=8, color="#777")


# --- 1) Ranking ----------------------------------------------------------
def grafico_ranking():
    d = pd.read_csv(cfg.P_RANKING).dropna(subset=["volume_negocios_M_eur"])
    d = d.sort_values("volume_negocios_M_eur")
    fig, ax = plt.subplots(figsize=(9.5, 5.5))
    barras = ax.barh(d["rede"], d["volume_negocios_M_eur"] / 1000, color=AZUL)
    barras[-1].set_color(VERMELHO)  # destaca o líder
    for rede, v, t in zip(d["rede"], d["volume_negocios_M_eur"],
                          d["transacoes"]):
        rotulo = f"{v/1000:.2f} mil M€"
        if not pd.isna(t):
            rotulo += f"  ·  {int(t):,} transações".replace(",", ".")
        ax.text(v / 1000 + 0.08, rede, rotulo, va="center", fontsize=9, color="#333")
    ax.set_xlabel("Volume de negócios em 2024 (mil milhões de €)")
    ax.set_xlim(0, d["volume_negocios_M_eur"].max() / 1000 * 1.28)
    ax.set_title("Quem mais transaciona em Portugal — grandes redes (2024)",
                 fontweight="bold", loc="left", pad=20)
    ax.text(0.0, 1.015, "KW não divulga volume de negócios (faturação 72 M€) — omitida",
            transform=ax.transAxes, fontsize=9, color="#777")
    ax.grid(axis="x", color="#eee", linewidth=0.8)
    ax.set_axisbelow(True)
    _fonte(fig, "Fontes: press releases das redes via Jornal de Negócios, ECO, Construir, "
                "Sol, Executive Digest (Jan–Fev 2025)")
    _guardar(fig, "01_ranking_agencias.png")


# --- 2) Mercado sem agência ---------------------------------------------
def grafico_mercado():
    d = pd.read_csv(cfg.P_MERCADO)
    vendas = d.loc[0, "valor"]
    redes = d.loc[1, "valor"]
    fig, ax = plt.subplots(figsize=(9.5, 5.6))
    ax.bar(["Vendas totais\n(INE 2024)", "Transações das\n5 grandes redes"],
           [vendas, redes], color=[AZUL, AZUL_CLARO], width=0.55)
    for i, v in enumerate([vendas, redes]):
        ax.text(i, v + 2500, f"{int(v):,}".replace(",", "."),
                ha="center", fontsize=11, fontweight="bold", color="#333")
    ax.yaxis.set_major_formatter(_milhar)
    ax.set_ylabel("Nº de transações")
    ax.set_ylim(0, vendas * 1.18)
    ax.set_title("Quanto do mercado passa pelas grandes redes?",
                 fontweight="bold", loc="left", pad=20)
    ax.text(0.0, 1.02,
            "Transações das redes incluem arrendamentos e dupla contagem → limite superior",
            transform=ax.transAxes, fontsize=9, color="#777")
    # caixa com a leitura honesta
    ax.annotate(
        "Portugal não publica quota oficial\nde venda por particular (FSBO).\n"
        "Mesmo no limite superior, a maioria\ndas vendas NÃO passa pelas 5 redes.",
        xy=(1, redes), xytext=(0.62, 0.55), textcoords="axes fraction",
        fontsize=9.5, color="#444",
        bbox=dict(boxstyle="round,pad=0.5", fc="#fbf3ee", ec=LARANJA, lw=1),
        arrowprops=dict(arrowstyle="->", color=LARANJA, lw=1.2))
    ax.grid(axis="y", color="#eee", linewidth=0.8)
    ax.set_axisbelow(True)
    _fonte(fig, "Fontes: INE — Estatísticas da Construção e Habitação 2024; "
                "transações das redes via ECO/Jornal de Negócios. Ver FONTES.md (nota metodológica).")
    _guardar(fig, "02_mercado_sem_agencia.png")


# --- 3) Vale a pena? -----------------------------------------------------
def grafico_vale_a_pena():
    d = pd.read_csv(cfg.P_CUSTO)
    p = cfg.parametros()
    break_even = p["comissao_padrao_pct"] * (1 + p["iva_pct"] / 100)
    fig, ax = plt.subplots(figsize=(9.5, 6))
    ax.plot(d["desconto_venda_pct"], d["liquido_com_agencia_pct"], color=AZUL,
            linewidth=2.4, label="Com agência (líquido após comissão 5%+IVA)")
    ax.plot(d["desconto_venda_pct"], d["liquido_sem_agencia_pct"], color=LARANJA,
            linewidth=2.4, label="Sem agência (líquido após desconto na venda)")
    # faixa do desconto observado sem mediação (5–10%)
    ax.axvspan(p["desconto_fsbo_min_pct"], p["desconto_fsbo_max_pct"],
               color=LARANJA, alpha=0.10)
    ax.text((p["desconto_fsbo_min_pct"] + p["desconto_fsbo_max_pct"]) / 2, 101.5,
            "desconto típico\nsem mediação: 5–10%", ha="center", fontsize=8.5,
            color=VERMELHO)
    # ponto de equilíbrio
    ax.axvline(break_even, color="#888", linewidth=1, linestyle="--")
    ax.annotate(f"equilíbrio: −{break_even:.1f}%\n(acima disto, a agência compensa)",
                xy=(break_even, 100 - break_even), xytext=(break_even + 1.2, 96.5),
                fontsize=9, color="#333",
                arrowprops=dict(arrowstyle="->", color="#888", lw=1))
    ax.set_xlabel("Desconto no preço de venda sem mediação (%)")
    ax.set_ylabel("Proveito líquido do vendedor (% do preço de mercado)")
    ax.set_xlim(0, 15)
    ax.set_ylim(85, 102.5)
    ax.set_title("Vale a pena vender sem imobiliária?", fontweight="bold", loc="left", pad=20)
    ax.text(0.0, 1.02, "Tempo médio de venda mediada: 4–6 meses", transform=ax.transAxes,
            fontsize=9, color="#777")
    ax.legend(loc="lower left", frameon=True, framealpha=0.9, fontsize=9)
    ax.grid(color="#eee", linewidth=0.8)
    ax.set_axisbelow(True)
    _fonte(fig, "Fontes: comissão 5%+IVA (idealista/Listoo); desconto 5–10% e prazo 4–6 "
                "meses para venda sem mediação (boavenda, vendoportugal, 2026)")
    _guardar(fig, "03_vale_a_pena.png")


# --- 4) Comissões na Europa ---------------------------------------------
def grafico_comissoes_europa():
    d = pd.read_csv(cfg.P_COMISSOES).sort_values("comissao_pct")
    cores = [VERMELHO if pais == "Portugal" else AZUL for pais in d["pais"]]
    fig, ax = plt.subplots(figsize=(9.5, 6))
    ax.barh(d["pais"], d["comissao_pct"], color=cores)
    for pais, v in zip(d["pais"], d["comissao_pct"]):
        ax.text(v + 0.08, pais, f"{v:.1f}%".replace(".", ","), va="center",
                fontsize=9, color="#333")
    ax.set_xlabel("Comissão de mediação típica (% do preço de venda)")
    ax.set_xlim(0, d["comissao_pct"].max() * 1.18)
    ax.set_title("A comissão portuguesa em contexto europeu",
                 fontweight="bold", loc="left", pad=20)
    ax.text(0.0, 1.02,
            "Portugal (5%) alinha com os EUA e fica ~3× acima do Reino Unido e Países Baixos",
            transform=ax.transAxes, fontsize=9, color="#777")
    ax.grid(axis="x", color="#eee", linewidth=0.8)
    ax.set_axisbelow(True)
    _fonte(fig, "Fontes: Bankrate, Tranio, allrealestateislocal, Observador (2026). "
                "Valores típicos; intervalos variam por país — ver FONTES.md")
    _guardar(fig, "04_comissoes_europa.png")


# --- 5) Alternativas ao 5% ----------------------------------------------
def grafico_alternativas():
    d = pd.read_csv(cfg.P_MODELOS)
    p = cfg.parametros()
    com_iva_frac = p["comissao_padrao_pct"] / 100 * (1 + p["iva_pct"] / 100)
    cruzamento = p["taxa_fixa_eur"] / com_iva_frac
    fig, ax = plt.subplots(figsize=(9.5, 6))
    px = d["preco_venda_eur"] / 1000
    ax.plot(px, d["custo_comissao_5pct_eur"], color=AZUL, linewidth=2.4,
            label="Comissão 5% + IVA")
    ax.plot(px, d["custo_taxa_fixa_eur"], color=LARANJA, linewidth=2.4,
            label=f"Taxa fixa {int(p['taxa_fixa_eur']):,} €".replace(",", "."))
    ax.fill_between(px, d["custo_taxa_fixa_eur"], d["custo_comissao_5pct_eur"],
                    where=(d["custo_comissao_5pct_eur"] > d["custo_taxa_fixa_eur"]),
                    color=LARANJA, alpha=0.10)
    ax.axvline(cruzamento / 1000, color="#888", linewidth=1, linestyle="--")
    ax.annotate(f"cruzamento ≈ {cruzamento/1000:.0f} mil €",
                xy=(cruzamento / 1000, p["taxa_fixa_eur"]),
                xytext=(cruzamento / 1000 + 60, p["taxa_fixa_eur"] + 9000),
                fontsize=9, color="#333",
                arrowprops=dict(arrowstyle="->", color="#888", lw=1))
    # exemplo: casa de 400 mil €
    custo400 = 400_000 * com_iva_frac
    ax.annotate(f"casa de 400 mil €:\n5%+IVA = {custo400:,.0f} €  vs  taxa fixa "
                f"{int(p['taxa_fixa_eur']):,} €".replace(",", "."),
                xy=(400, custo400), xytext=(250, custo400 + 6000), fontsize=8.5,
                color=VERMELHO,
                arrowprops=dict(arrowstyle="->", color=VERMELHO, lw=1))
    ax.yaxis.set_major_formatter(_euro)
    ax.set_xlabel("Preço de venda (mil €)")
    ax.set_ylabel("Custo para o vendedor")
    ax.set_xlim(px.min(), px.max())
    ax.set_ylim(0, d["custo_comissao_5pct_eur"].max() * 1.05)
    ax.set_title("Alternativas ao modelo de 5%: a comissão não escala com o serviço",
                 fontweight="bold", loc="left", pad=20)
    ax.text(0.0, 1.02, f"Poupança nacional potencial estimada: {int(p['poupanca_anual_nacional_M_eur'])} M€/ano",
            transform=ax.transAxes, fontsize=9, color="#777")
    ax.legend(loc="upper left", frameon=True, framealpha=0.9, fontsize=9)
    ax.grid(color="#eee", linewidth=0.8)
    ax.set_axisbelow(True)
    _fonte(fig, "Fontes: modelo de taxa fixa via Jornal de Negócios (C-Studio) e "
                "Diário Imobiliário (2026); IVA 23%")
    _guardar(fig, "05_alternativas_modelo.png")


def main() -> int:
    if not cfg.P_RANKING.exists():
        raise SystemExit("Faltam dados processed — corre build_dataset.py primeiro.")
    print("== gráficos ==")
    grafico_ranking()
    grafico_mercado()
    grafico_vale_a_pena()
    grafico_comissoes_europa()
    grafico_alternativas()
    return 0


if __name__ == "__main__":
    sys.exit(main())
