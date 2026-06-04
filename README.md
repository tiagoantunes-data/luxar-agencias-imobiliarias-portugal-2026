# Mercado de Agências Imobiliárias em Portugal (2026)

Análise em dados do mercado de **mediação imobiliária** em Portugal: quem vende, quanto
custa, e se o modelo de **comissão de 5%** ainda se justifica. Projeto da
**[Luxar](https://luxar.pt)** — dados, automação e IA aplicada ao imobiliário português.

Cinco perguntas, cinco gráficos, todos com **fonte verificada no rodapé**.

## A narrativa — 5 perguntas

| # | Pergunta | Resposta curta (2024) | Gráfico |
|---|----------|-----------------------|---------|
| 1 | Quem mais transaciona? | **RE/MAX** lidera com **7,12 mil M€** de volume; seguem-se Century 21 (4,31), ERA (2,0) e Zome (1,8) | `01_ranking_agencias.png` |
| 2 | Quantas vendas sem agência? | Sem estatística oficial FSBO em PT. Das **156 325** vendas do INE, a **maioria não passa** pelas 5 grandes redes (mesmo no limite superior) | `02_mercado_sem_agencia.png` |
| 3 | Vale a pena usar imobiliária? | Vender sem mediação fecha **5–10% abaixo**; como a comissão equivale a **6,15%** (5%+IVA), o **break-even é −6,2%** — abaixo disso a agência compensa | `03_vale_a_pena.png` |
| 4 | A comissão é justa? | Portugal (**5%**) alinha com os EUA e fica **~3× acima** do Reino Unido e Países Baixos (~1,5%) | `04_comissoes_europa.png` |
| 5 | Que alternativas ao 5%? | **Taxa fixa (5 000 €)**: acima de ~**81 mil €** de preço já poupa; poupança nacional potencial estimada **850 M€/ano** | `05_alternativas_modelo.png` |

## Nota sobre fontes e honestidade dos dados

> Regra do projeto: **nunca dados assumidos** — cada número tem URL e data de consulta
> ([`data/raw/FONTES.md`](data/raw/FONTES.md)). Consultas realizadas em **2026-06-04**.

- **Ranking (P1):** resultados anuais reportados pelas próprias redes (press releases) e
  compilados pela imprensa económica (Jornal de Negócios, ECO, Construir, Sol, Executive
  Digest). A **KW não divulga** volume nem nº de transações (só faturação, 72 M€) — fica
  **omitida** do ranking de volume em vez de estimada.
- **Mercado total (P2):** INE — Estatísticas da Construção e Habitação 2024.
  **Importante:** Portugal **não publica** quota oficial de venda por particular (FSBO). As
  transações reportadas pelas redes **incluem arrendamentos e dupla contagem** (agência do
  comprador + do vendedor), pelo que servem apenas como **limite superior** da sua quota de
  vendas — o gráfico 2 trata isto explicitamente, sem inventar uma percentagem FSBO.
- **Comissões na Europa (P4):** valores **típicos** por país (Bankrate, Tranio, etc.); os
  intervalos variam por país e por quem paga — documentado em FONTES.md.

## Metodologia (cálculos auditáveis)

Toda a transformação está em [`src/build_dataset.py`](src/build_dataset.py); os gráficos
em [`src/make_charts.py`](src/make_charts.py). Dois cálculos derivados:

- **Break-even da mediação (P3).** Comissão efetiva = `5% × 1,23 (IVA) = 6,15%`. É o
  desconto na venda sem mediação a partir do qual o vendedor fica pior do que com agência.
  Como o desconto observado sem mediação é **5–10%**, na maioria dos casos a agência
  compensa — mas a margem é estreita.
- **Cruzamento dos modelos (P5).** `taxa_fixa ÷ comissão_efetiva = 5 000 ÷ 0,0615 ≈
  81 300 €`. Abaixo deste preço a percentagem é mais barata; acima, a taxa fixa poupa cada
  vez mais, porque **a comissão de 5% não escala com o serviço prestado**.

## Estrutura
```
luxar-agencias-imobiliarias-portugal-2026/
├── data/
│   ├── raw/         # inputs verificados (CSV) + FONTES.md
│   └── processed/   # datasets limpos/derivados (gerados pelo pipeline)
├── src/
│   ├── config.py         # paths + leitura de parâmetros
│   ├── build_dataset.py  # raw -> processed (ranking, mercado, custo, comissões, modelos)
│   └── make_charts.py    # 5 gráficos PNG (um por pergunta)
├── outputs/graficos/     # 01_ranking … 05_alternativas_modelo
├── requirements.txt
└── run_pipeline.sh
```

## Como correr
```bash
pip install -r requirements.txt
./run_pipeline.sh          # build_dataset.py + make_charts.py
```

## Fontes de dados (consultadas 2026-06-04)
Detalhe completo de URLs em [`data/raw/FONTES.md`](data/raw/FONTES.md).

1. Resultados 2024 das redes — press releases via Jornal de Negócios / ECO / Construir / Sol
2. Transações e preços 2024 — **INE**, Estatísticas da Construção e Habitação
3. Comissão 5%+IVA e desconto FSBO 5–10% — idealista, Listoo, boavenda, vendoportugal
4. Comissões internacionais — Bankrate, Tranio, allrealestateislocal
5. Modelo de taxa fixa — Jornal de Negócios (C-Studio), Diário Imobiliário

---
*Metodologia e fontes documentadas. Correto antes de bonito.*
