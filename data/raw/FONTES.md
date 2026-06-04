# Fontes de dados — Mercado de Agências Imobiliárias em Portugal

> Regra do projeto: **nunca dados assumidos** — cada número tem URL e data de consulta.
> Consultas realizadas em **2026-06-04**.

## 1. Ranking de redes imobiliárias (2024) — `agencias_redes_2024.csv`

Resultados anuais reportados pelas próprias redes (press releases) e compilados pela
imprensa económica:

- **RE/MAX** — volume de negócios **7,12 mil M€** (+24,5%), **~69 000 transações**
  (vendas+arrendamentos), 412 agências, 10 818 consultores.
  - Jornal de Negócios: https://www.jornaldenegocios.pt/empresas/imobiliario/detalhe/faturacao-das-quatro-maiores-imobiliarias-subiu-26-para-valores-recorde
  - ECO: https://eco.sapo.pt/2025/02/19/faturacao-das-quatro-maiores-imobiliarias-dispara-26-para-valores-recorde/
  - Sol: https://sol.sapo.pt/2025/02/10/remax-finaliza-2024-com-movimento-de-712-mil-milhoes-de-euros/
- **Century 21** — volume **4,31 mil M€** (+18%), **25 927 transações** (20 653 vendas +
  5 274 arrendamentos), faturação **116,8 M€** (+31%), 220 agências.
  - Construir: https://www.construir.pt/2025/01/26/century-21-portugal-regista-mais-de-25-mil-transaccoes-e-um-volume-de-43mme-em-2024
  - Executive Digest: https://executivedigest.sapo.pt/noticias/faturacao-da-imobiliaria-century-21-portugal-sobe-31-para-1168-milhoes-de-euros-em-2024/
- **ERA** — volume **~2 mil M€**, **~12 200 transações**, faturação **>100 M€** (+21,4%).
  - ECO / Jornal de Negócios (artigo das 4 maiores, acima).
- **Keller Williams (KW)** — faturação **72 M€** (+33%); volume e nº de transações não
  divulgados publicamente → campos vazios no CSV (não assumidos).
  - ECO (artigo das 4 maiores, acima).
- **Zome** — volume **~1,8 mil M€**, **>10 000 transações**, faturação **40 M€** (+33%).
  - ECO (artigo das 4 maiores, acima).

## 2. Mercado total (INE, 2024) — `ine_transacoes_2024.csv`

- **156 325 alojamentos** transacionados em 2024 (+14,5%): **124 445 existentes** +
  **31 880 novos**. Preço mediano **1 777 €/m²** (+10,3%).
  - INE — Estatísticas da Construção e Habitação 2024:
    https://www.ine.pt/ngt_server/attachfileu.jsp?look_parentBoui=738029493&att_display=n&att_download=y
  - Cobertura: RTP https://www.rtp.pt/noticias/pais/precos-da-habitacao-subiram-103-em-2024_a1649818

> **Nota metodológica (pergunta 2).** Portugal **não publica** uma estatística oficial de
> quota FSBO (*For Sale By Owner* / venda por particular). As transações reportadas pelas
> redes incluem **arrendamentos** e sofrem de **dupla contagem** (agência do comprador +
> agência do vendedor), pelo que não somam de forma limpa contra o total de vendas do INE.
> O gráfico 2 trata isto de forma explícita como **estimativa com limites**, nunca como
> facto fechado. Benchmark internacional FSBO (EUA ~7%) usado apenas como referência.

## 3. Comissões em Portugal e na Europa — `comissoes_europa.csv`

- **Portugal: 5% + IVA** é a comissão padrão das grandes redes (intervalo de mercado 3–6%).
  - idealista/news, Listoo, Observador:
    https://observador.pt/opiniao/comissoes-imobiliarias-o-motor-oculto-da-crise-da-habitacao-em-portugal/
- Comparação internacional (valores **típicos**; variam por país e por quem paga):
  - Reino Unido ~1,5% · Países Baixos ~1,5% · Nórdicos 1–2% · Itália ~3% · Alemanha 3–6% ·
    Espanha 3–5% · Finlândia 3–5% · França 4,5–8% · **EUA 5,7%** (média nacional, Mai 2026).
  - Bankrate: https://www.bankrate.com/mortgages/agent-fees-commissions/
  - Tranio: https://tranio.com/articles/real_estate_agents_commissions_in_various_countries/
  - allrealestateislocal: https://allrealestateislocal.com/real-estate-agent-commissions-by-country/

## 4. Custo/benefício e modelos alternativos — `parametros_modelo.csv`

- Imóveis vendidos **sem mediação fecham 5–10% abaixo** de equivalentes mediados; tempo
  médio de venda **4–6 meses**.
  - boavenda: https://boavenda.pt/comparar-comissoes-imobiliarias
  - vendoportugal: https://www.vendoportugal.com/pt/blog/VenderSemAgente
- **Modelo de taxa fixa (5 000 €)**: poupança média **8 600 €/transação**, **redução média
  de preço 3,89%**, poupança nacional potencial **850 M€/ano**.
  - Jornal de Negócios (C-Studio): https://www.jornaldenegocios.pt/c-studio/detalhe/taxa-fixa-de-5000-a-nova-forma-de-vender-casa-e-poupar-milhares
  - Diário Imobiliário: https://diarioimobiliario.pt/Taxa-fixa-de-5-mil-euros-nas-comissoes-imobiliarias-pode-gerar-poupanca-anual-de-850-milhoes

## 5. Regulação — IMPIC (contexto)

- A atividade de mediação exige **licença AMI** do IMPIC (Lei 15/2013). O nº exato de
  mediadoras ativas não foi obtido por dados abertos à data → não incluído (não assumido).
  - IMPIC: https://www.impic.pt/impic/pt-pt/consultar/empresas-titulares-de-licenca-de-mediacao-imobiliaria
