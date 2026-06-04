# Mercado de Agências Imobiliárias em Portugal (2026)

Análise em dados do mercado de **mediação imobiliária** em Portugal: quem vende, quanto
custa, e se o modelo de **comissão de 5%** ainda se justifica. Projeto da
**[Luxar](https://luxar.pt)** — dados, automação e IA aplicada ao imobiliário português.

Cinco perguntas, cinco gráficos, todos com **fonte verificada no rodapé**. Dados de
mercado referentes a **2025**.

## A narrativa — 5 perguntas

| # | Pergunta | Resposta curta (2025) | Gráfico |
|---|----------|-----------------------|---------|
| 1 | Quem mais transaciona? | **RE/MAX** lidera com **8,67 mil M€** de volume; seguem-se Century 21 (5,31), ERA (2,5) e Zome (2,28) | `01_ranking_agencias.png` |
| 2 | Quanto do mercado passa pelas grandes redes? | As 4 redes com volume divulgado somam **~46%** do valor transacionado (**41,2 mil M€**, INE); **~54%** é "Outros / sem agência (estimativa)" | `02_mercado_sem_agencia.png` |
| 3 | Vale a pena usar imobiliária? | Vender sem mediação fecha **5–10% abaixo**; como a comissão equivale a **6,15%** (5%+IVA), o **break-even é −6,2%** — abaixo disso a agência compensa | `03_vale_a_pena.png` |
| 4 | Como se compara a comissão? | Portugal **3–6% (típ. 5%)**; intervalos europeus verificados por país, do **Reino Unido (1,2–1,8%)** à **França (3–10%)** | `04_comissoes_europa.png` |
| 5 | Que alternativas ao 5%? | **Taxa fixa (5 000 €)**: acima de ~**81 mil €** de preço já poupa; poupança nacional potencial estimada **850 M€/ano** | `05_alternativas_modelo.png` |

## Nota sobre fontes e honestidade dos dados

> Regra do projeto: **nunca dados assumidos** — cada número tem URL e data de consulta
> ([`data/raw/FONTES.md`](data/raw/FONTES.md)). Consultas realizadas em **2026-06-04**.

- **Ranking (P1):** resultados 2025 reportados pelas próprias redes (press releases) e
  compilados pela imprensa (Construir, SAPO, Notícias ao Minuto, idealista). Só entram redes
  com **volume confirmado por fonte**; a **KW não divulga** volume → fica **omitida** em vez
  de estimada.
- **Quota de mercado (P2):** métrica em **valor (€)**, não em nº de transações — o nº de
  transações sofre de **dupla contagem** impossível de resolver (agência do comprador + do
  vendedor). Compara-se o volume reportado por cada rede com o **valor total transacionado
  pelo INE em 2025 (41,2 mil M€)**. Ressalva assumida no gráfico: o volume das redes **pode
  incluir dupla contagem** e arrendamentos, logo a quota real será algo inferior a 46%.
- **Comissões (P4):** **intervalos verificados, uma fonte por país** (não médias genéricas)
  e **apenas países europeus** (EUA fora do âmbito). Países sem fonte própria fiável foram
  **excluídos**. Onde a fonte indica um valor típico, ele é marcado (losango). **Alemanha e
  Itália** têm comissão repartida/por parte (comprador e vendedor), pelo que **não são
  diretamente comparáveis** a Portugal sem essa ressalva. Título deliberadamente **neutro**
  — sem comparações absolutas; só passará a afirmação forte quando os dados a suportarem.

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

1. Resultados 2025 das redes — press releases via Construir / SAPO / Notícias ao Minuto / idealista
2. Valor e nº de transações 2025 — **INE**, Estatísticas de Preços da Habitação
3. Comissão 5%+IVA e desconto FSBO 5–10% — idealista, Listoo, boavenda, vendoportugal
4. Comissões europeias — uma fonte por país (HomeOwners Alliance, krib.nl, RealAdvisor,
   direitoespanha, rosepartner, Galian, Observador)
5. Modelo de taxa fixa — Jornal de Negócios (C-Studio), Diário Imobiliário

---
*Metodologia e fontes documentadas. Correto antes de bonito.*
