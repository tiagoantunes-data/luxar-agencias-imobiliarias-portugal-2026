# Fontes de dados — Mercado de Agências Imobiliárias em Portugal

> Regra do projeto: **nunca dados assumidos** — cada número tem URL e data de consulta.
> Consultas realizadas em **2026-06-04**. Dados de mercado referentes a **2025**.

## 1. Ranking de redes imobiliárias (2025) — `agencias_redes_2025.csv`

Resultados anuais de 2025 reportados pelas próprias redes (press releases) e compilados
pela imprensa do setor (**Construir, SAPO, Notícias ao Minuto, idealista**, Jan–Mar 2026).
Regra aplicada: **só redes com volume confirmado por fonte** entram no gráfico de volume.

- **RE/MAX** — volume de negócios **8,67 mil M€** (+21,7%), **74 313 transações**
  (vendas+arrendamentos), 11 350 consultores.
  - Vida Imobiliária: https://vidaimobiliaria.com/noticias/mercados/remax-mediou-neg%C3%B3cios-de-867-mil-milh%C3%B5es-em-2025/
  - Diário Imobiliário: https://www.diarioimobiliario.pt/RE-MAX-movimenta-8-67-mil-milhoes-de-euros-em-2025-e-cresce-21-7
  - Construir: https://www.construir.pt/2026/02/26/remax-finaliza-2025-com-movimento-de-867mme
- **Century 21** — volume **5,31 mil M€**, **26 797 transações**.
- **ERA** — volume **~2,5 mil M€**, **>13 000 transações**.
- **Zome** — volume **~2,28 mil M€**, **11 320 transações**.
  - Compilação 2025: idealista/news
    https://www.idealista.pt/news/imobiliario/habitacao/2026/03/09/74278-imobiliarias-de-boa-saude-em-portugal-negocio-fechou-2025-a-crescer
- **Keller Williams (KW)** — **não divulga** volume nem nº de transações de 2025 →
  **omitida** do ranking de volume (não assumida).

## 2. Quota das grandes redes no mercado (valor, 2025) — `ine_mercado_2025.csv`

Métrica em **valor (€)**, não em nº de transações — o número de transações sofre de
**dupla contagem** impossível de resolver (agência do comprador + do vendedor).

- **Valor total transacionado em 2025: 41,2 mil M€** (+21,7%): **30,5 mil M€** existentes
  + **10,7 mil M€** novos. **169 812 alojamentos** transacionados (+8,6%, máximo da série).
  - INE — Estatísticas de Preços da Habitação 2025 (via Dinheiro Vivo / CNN Portugal):
    https://dinheirovivo.dn.pt/economia/preos-das-casas-sobem-168-em-2025-para-2076-eurosm2
  - INE (portal): https://www.ine.pt/xportal/xmain?xpid=INE&xpgid=ine_tema&tema_cod=1610&xlang=pt

> As 4 redes com volume divulgado somam **18,76 mil M€** → **~46% do valor** transacionado.
> A fatia restante (**~54%**) é rotulada **"Outros / sem agência (estimativa)"** — não se
> inventa a sua repartição entre pequenas agências e particulares (FSBO), por não existir
> dado oficial. Ressalva adicional: o volume das redes **pode incluir dupla contagem**
> (agência do comprador + do vendedor) e arrendamentos, pelo que a quota real será algo inferior.

## 3. Comissão de mediação por país — `comissoes_europa.csv`

**Intervalos verificados, uma fonte por país** (não médias genéricas). **Apenas países
europeus** com fonte própria fiável. Excluídos: EUA (fora do âmbito europeu), Finlândia e
países nórdicos isolados (sem fonte própria por país).

| País | Intervalo | Típico | Quem paga | Fonte |
|------|-----------|--------|-----------|-------|
| Reino Unido | 1,2–1,8% | 1,42% | vendedor | HomeOwners Alliance |
| Países Baixos | 0,92–1,57% | 1,16% | vendedor | krib.nl |
| Itália | 2–5% | — | por parte (comprador+vendedor) | RealAdvisor / immobiliare.it |
| Espanha | 3–5% | — | vendedor | vendoportugal / direitoespanha |
| Alemanha | 3–7% | — | repartido (comprador+vendedor) | rosepartner / HomestagingKI |
| França | 3–10% | 4,87% | vendedor | Galian / Nicolas-Benoit Immobilier |
| Portugal | 3–6% | 5,0% | vendedor | idealista / Listoo / Observador |

URLs:
- Reino Unido: https://hoa.org.uk/advice/guides-for-homeowners/i-am-selling/how-much-should-i-pay-the-estate-agent/
- Países Baixos: https://krib.nl/en/sell-house/costs/what-does-a-real-estate-agent-cost
- Itália: https://realadvisor.it/it/blog/percentuale-agenzia-immobiliare · https://www.immobiliare.it/news/economia/contratti-e-documenti/la-provvigione-agenzia-immobiliare-come-si-calcola-146123/
- Espanha: https://www.vendoportugal.com/en/blog/comissoes-imobiliarias-em-portugal-por-que-sao-tao-elevadas · https://www.direitoespanha.com/regulamentacao-dos-honorarios-dos-agentes-imobiliarios-em-espanha/
- Alemanha: https://www.rosepartner.de/en/lawfirm-germany-lawyer-brokerage-law-commission.html · https://www.homestagingki.com/en/blog/maklerprovision-2025-who-pays-what-and-when-2
- França: https://nicolas-benoit-immobilier.fr/actualite/combien-prend-une-agence-immobiliere-pour-vendre-un-bien-en-2025
- Portugal: https://observador.pt/opiniao/comissoes-imobiliarias-o-motor-oculto-da-crise-da-habitacao-em-portugal/

> **Nota de comparabilidade:** na Alemanha e na Itália a comissão é **repartida/por parte**
> (comprador e vendedor), ao contrário de Portugal, onde é paga pelo vendedor. Os intervalos
> não são, por isso, diretamente comparáveis lado a lado sem esta ressalva.

## 4. Custo/benefício e modelos alternativos — `parametros_modelo.csv`

- Imóveis vendidos **sem mediação fecham 5–10% abaixo** de equivalentes mediados; tempo
  médio de venda **4–6 meses**.
  - boavenda: https://boavenda.pt/comparar-comissoes-imobiliarias
  - vendoportugal: https://www.vendoportugal.com/pt/blog/VenderSemAgente
- **Modelo de taxa fixa (5 000 €)**: poupança média **8 600 €/transação**, **redução média
  de preço 3,89%**, poupança nacional potencial **850 M€/ano**.
  - Jornal de Negócios (C-Studio): https://www.jornaldenegocios.pt/c-studio/detalhe/taxa-fixa-de-5000-a-nova-forma-de-vender-casa-e-poupar-milhares
  - Diário Imobiliário: https://diarioimobiliario.pt/Taxa-fixa-de-5-mil-euros-nas-comissoes-imobiliarias-pode-gerar-poupanca-anual-de-850-milhoes
