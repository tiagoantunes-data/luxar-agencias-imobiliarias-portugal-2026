"""Limpa e deriva os datasets de data/raw/ -> data/processed/.

Transformações (todas reversíveis e auditáveis):
  1. ranking_agencias  — ordena redes por volume de negócios.
  2. mercado_split     — total INE de vendas vs estimativa de mediação (com limites).
  3. custo_beneficio   — proveito líquido do vendedor: com agência vs sem agência.
  4. comissoes_europa  — comissões típicas por país (passa-as a limpo, ordenadas).
  5. modelos_comissao  — custo ao vendedor por preço de venda: 5% vs taxa fixa.

Corre:  python src/build_dataset.py
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

import config as cfg


def build_ranking() -> pd.DataFrame:
    a = pd.read_csv(cfg.F_AGENCIAS)
    a = a.sort_values("volume_negocios_M_eur", ascending=False, na_position="last")
    a.to_csv(cfg.P_RANKING, index=False)
    print(f"  gravado: data/processed/{cfg.P_RANKING.name}")
    return a


def build_mercado() -> pd.DataFrame:
    """Pergunta 2 — quanto do mercado passa por agência.

    Honestidade: Portugal não publica quota FSBO oficial. Construímos uma
    estimativa COM LIMITES a partir de dados verificados:
      - vendas totais (INE): habitações existentes + novas;
      - 'footprint' das 5 grandes redes: nº de transações reportadas — mas inclui
        arrendamentos e dupla contagem, logo é um LIMITE SUPERIOR da sua quota de
        vendas. Diferença = vendas fora das grandes redes (pequenas agências +
        particulares/FSBO), não desagregável com dados públicos.
    """
    ine = pd.read_csv(cfg.F_INE).set_index("indicador")["valor"]
    vendas_totais = float(ine["habitacoes_existentes"] + ine["habitacoes_novas"])

    ag = pd.read_csv(cfg.F_AGENCIAS)
    grandes_redes_transacoes = float(ag["transacoes"].sum(skipna=True))  # inclui arrendamento

    linhas = [
        {"categoria": "Vendas totais (INE 2024)", "valor": vendas_totais,
         "nota": "habitações existentes + novas"},
        {"categoria": "Transações das 5 grandes redes",
         "valor": grandes_redes_transacoes,
         "nota": "LIMITE SUPERIOR: inclui arrendamentos e dupla contagem"},
    ]
    df = pd.DataFrame(linhas)
    df.to_csv(cfg.P_MERCADO, index=False)
    print(f"  gravado: data/processed/{cfg.P_MERCADO.name}")
    return df


def build_custo_beneficio() -> pd.DataFrame:
    """Pergunta 3 — proveito líquido do vendedor (em % do preço de mercado com agência).

    Com agência: vende a 100% do preço de mercado, paga comissão (com IVA).
    Sem agência: poupa a comissão, mas vende com desconto (5–10%, fonte verificada).
    Calcula-se o desconto de equilíbrio (break-even) onde os dois cenários se igualam.
    """
    p = cfg.parametros()
    com_iva = p["comissao_padrao_pct"] * (1 + p["iva_pct"] / 100)  # 5% * 1,23 = 6,15%
    descontos = np.arange(0, 15.01, 0.5)  # 0% a 15% de desconto na venda sem agência

    com_agencia = 100 - com_iva                       # proveito líquido constante
    sem_agencia = 100 - descontos                     # sem comissão, mas com desconto
    df = pd.DataFrame({
        "desconto_venda_pct": descontos,
        "liquido_com_agencia_pct": com_agencia,
        "liquido_sem_agencia_pct": sem_agencia,
    })
    df.attrs["break_even_desconto"] = com_iva  # desconto que iguala os cenários
    df.to_csv(cfg.P_CUSTO, index=False)
    print(f"  gravado: data/processed/{cfg.P_CUSTO.name} "
          f"(break-even desconto = {com_iva:.2f}%)")
    return df


def build_comissoes() -> pd.DataFrame:
    c = pd.read_csv(cfg.F_COMISSOES).sort_values("comissao_pct")
    c.to_csv(cfg.P_COMISSOES, index=False)
    print(f"  gravado: data/processed/{cfg.P_COMISSOES.name}")
    return c


def build_modelos() -> pd.DataFrame:
    """Pergunta 5 — custo ao vendedor por preço de venda: 5%+IVA vs taxa fixa 5 000 €.

    Mostra o ponto de cruzamento: abaixo dele a percentagem é mais barata; acima,
    a taxa fixa poupa milhares (a comissão de 5% não escala com o serviço prestado).
    """
    p = cfg.parametros()
    com_iva_frac = p["comissao_padrao_pct"] / 100 * (1 + p["iva_pct"] / 100)
    taxa_fixa = p["taxa_fixa_eur"]
    precos = np.arange(50_000, 800_001, 10_000)
    custo_pct = precos * com_iva_frac
    custo_fixo = np.full_like(precos, taxa_fixa, dtype=float)
    cruzamento = taxa_fixa / com_iva_frac  # preço onde 5%+IVA == taxa fixa
    df = pd.DataFrame({
        "preco_venda_eur": precos,
        "custo_comissao_5pct_eur": custo_pct,
        "custo_taxa_fixa_eur": custo_fixo,
    })
    df.attrs["preco_cruzamento"] = cruzamento
    df.to_csv(cfg.P_MODELOS, index=False)
    print(f"  gravado: data/processed/{cfg.P_MODELOS.name} "
          f"(cruzamento = {cruzamento:,.0f} €)")
    return df


def main() -> int:
    print("== build dataset ==")
    build_ranking()
    build_mercado()
    build_custo_beneficio()
    build_comissoes()
    build_modelos()
    return 0


if __name__ == "__main__":
    sys.exit(main())
