# 📡 Painel de Ordens de Serviço · Service Orders Dashboard

[🇧🇷 Português](#português) · [🇺🇸 English](#english)

> **Dados 100% fictícios · 100% fictional data.** Este repositório usa uma base gerada artificialmente. Nenhum dado real de clientes, técnicos ou da empresa está versionado aqui. / This repository uses synthetic data only. No real customer, technician or company data is versioned.

![Visão geral · Overview](docs/dashboard_visao_geral.png)
![Assuntos por técnico e por cidade · Service types by technician and city](docs/dashboard_assuntos.png)

---

## Português

### O projeto

Dashboard interativo, em tema escuro, que transforma a planilha mensal de ordens de serviço (O.S.) da equipe técnica de um provedor de internet em uma visão clara da operação: **quanto se atende, onde, quem atende e que tipo de serviço é feito**.

Foi construído a partir de um caso real e depois adaptado para ser publicado com segurança: dados reais e configuração privada ficam fora do Git, e o repositório traz uma base fictícia para demonstração.

### O que o painel responde

- Quantas O.S. foram finalizadas no mês, por dia, e qual foi o dia de pico?
- Quais cidades e técnicos concentram mais atendimentos?
- Qual a carga de clientes por técnico em cada cidade?
- Quantas O.S. existem para cada 1.000 clientes de uma cidade?
- Quais tipos de serviço pesam mais em cada técnico e em cada cidade?

### Destaques

- **Indicadores do topo:** total de O.S., média por dia, técnicos, cidade com mais O.S. e dia de pico.
- **Série diária** em gráfico de área, com linha de média e destaque do pico.
- **Rosca de clientes por cidade** e **clientes por técnico** em cada cidade.
- **Barras empilhadas** de O.S. por assunto × técnico e assunto × cidade, com **filtro interativo** (adicionar, remover, mostrar todos, limpar) e legenda clicável.
- **Tabelas** de O.S. por 1.000 clientes e de técnicos por cidade.

### Competências demonstradas

| Área | O que foi feito |
|---|---|
| **Tratamento de dados (pandas)** | Padronização de grafias, remoção de colunas vazias, tratamento de valores nulos e de registros sem vínculo, remoção de duplicados |
| **Análise e métricas** | Indicadores derivados, como O.S. por 1.000 clientes e clientes por técnico |
| **Visualização (Plotly)** | Áreas, roscas, barras horizontais e empilhadas, com anotações e tema escuro próprio |
| **Aplicação web (Streamlit)** | Estado de sessão, filtros interativos, cache de dados e layout em colunas |
| **Design de interface** | CSS personalizado (cartões, indicadores, tabelas com etiquetas) a partir de um modelo de referência |
| **Privacidade por padrão** | Dados e configurações reais fora do Git, base sintética reprodutível e script de limpeza que remove colunas sensíveis |

### Tecnologias

Python · pandas · Plotly · Streamlit · openpyxl

### Como executar

```bash
pip install -r requirements.txt
python -m streamlit run dashboard_os.py
```

Sem nenhuma configuração, o painel abre com os dados fictícios de `dados/exemplo_os.xlsx`.

### Privacidade dos dados

| O que | Onde fica | Vai para o Git? |
|---|---|---|
| Dados de exemplo (fictícios) | `dados/exemplo_os.xlsx` | Sim |
| Configuração de exemplo (fictícia) | `config.exemplo.json` | Sim |
| Planilha real | `dados/` (qualquer outro arquivo) | **Não** (`.gitignore`) |
| Configuração real (clientes por cidade, técnicos) | `config.local.json` | **Não** (`.gitignore`) |

Para usar com dados reais, apenas no seu computador:

1. Copie `config.exemplo.json` para `config.local.json`, preencha com os valores reais e aponte `arquivo_dados` para a sua planilha.
2. Se precisar limpar a planilha bruta: `python tratar_dados.py bruto.xlsx dados/os_tratado.xlsx`. O script remove colunas sensíveis (como bairro e referência, que podem conter endereços) e aplica as correções definidas na configuração.
3. Rode o painel normalmente. O selo no topo mostra "AO VIVO" com dados reais e "DEMO · DADOS FICTÍCIOS" com os de exemplo.

### Estrutura

```
dashboard_os.py          # painel (Streamlit + Plotly)
tratar_dados.py          # limpeza dos dados brutos
gerar_dados_exemplo.py   # gera a base fictícia (semente fixa)
config.exemplo.json      # configuração fictícia
dados/exemplo_os.xlsx    # dados fictícios
.streamlit/config.toml   # tema escuro
docs/                    # capturas de tela
```

### Autor

[@nicolas1m](https://github.com/nicolas1m)

### Licença

MIT. Veja [`LICENSE`](LICENSE).

---

## English

### The project

An interactive dark-themed dashboard that turns the monthly service-order (S.O.) spreadsheet of an internet provider's field team into a clear view of the operation: **how much work is done, where, by whom, and what kind of service it is**.

It was built from a real use case and then reworked to be published safely: real data and private configuration stay out of Git, and the repository ships with a synthetic dataset for demonstration.

### Questions the dashboard answers

- How many S.O. were completed in the month, per day, and which day was the peak?
- Which cities and technicians concentrate the most work?
- What is the customer load per technician in each city?
- How many S.O. are there for every 1,000 customers in a city?
- Which service types weigh the most for each technician and each city?

### Highlights

- **Top indicators:** total S.O., daily average, technicians, busiest city and peak day.
- **Daily series** as an area chart, with an average line and a peak callout.
- **Customers-by-city donut** and **customers per technician** in each city.
- **Stacked bars** of S.O. by service type × technician and service type × city, with an **interactive filter** (add, remove, show all, clear) and a clickable legend.
- **Tables** with S.O. per 1,000 customers and technicians per city.

### Skills demonstrated

| Area | What was done |
|---|---|
| **Data cleaning (pandas)** | Spelling standardization, empty-column removal, handling of nulls and unlinked records, deduplication |
| **Analysis and metrics** | Derived indicators such as S.O. per 1,000 customers and customers per technician |
| **Visualization (Plotly)** | Area, donut, horizontal and stacked bar charts with annotations and a custom dark theme |
| **Web app (Streamlit)** | Session state, interactive filters, data caching and column layout |
| **UI design** | Custom CSS (cards, KPIs, badge-style tables) based on a reference mockup |
| **Privacy by default** | Real data and settings kept out of Git, a reproducible synthetic dataset, and a cleaning script that drops sensitive columns |

### Tech stack

Python · pandas · Plotly · Streamlit · openpyxl

### Getting started

```bash
pip install -r requirements.txt
python -m streamlit run dashboard_os.py
```

With no configuration, the dashboard opens using the synthetic data in `dados/exemplo_os.xlsx`.

### Data privacy

| What | Where | Committed to Git? |
|---|---|---|
| Sample data (synthetic) | `dados/exemplo_os.xlsx` | Yes |
| Sample configuration (synthetic) | `config.exemplo.json` | Yes |
| Real spreadsheet | `dados/` (any other file) | **No** (`.gitignore`) |
| Real configuration (customers per city, technicians) | `config.local.json` | **No** (`.gitignore`) |

To use real data, on your own machine only:

1. Copy `config.exemplo.json` to `config.local.json`, fill in the real values and point `arquivo_dados` to your spreadsheet.
2. To clean a raw spreadsheet: `python tratar_dados.py raw.xlsx dados/os_tratado.xlsx`. The script drops sensitive columns (such as neighborhood and reference, which may contain addresses) and applies the corrections defined in the configuration.
3. Run the dashboard as usual. The badge at the top reads "AO VIVO" (live) with real data and "DEMO · DADOS FICTÍCIOS" (demo, synthetic data) with the sample data.

### Project structure

```
dashboard_os.py          # dashboard (Streamlit + Plotly)
tratar_dados.py          # raw data cleaning
gerar_dados_exemplo.py   # synthetic data generator (fixed seed)
config.exemplo.json      # sample configuration
dados/exemplo_os.xlsx    # synthetic data
.streamlit/config.toml   # dark theme
docs/                    # screenshots
```

### Author

[@nicolas1m](https://github.com/nicolas1m)

### License

MIT. See [`LICENSE`](LICENSE).
