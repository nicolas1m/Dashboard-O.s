# Painel de Ordens de Serviço

Dashboard interativo em tema escuro para acompanhar as ordens de serviço (O.S.) da equipe técnica de um provedor de internet: volume por dia, cidade, técnico e tipo de serviço, além da relação entre O.S. e base de clientes.

> **Dados 100% fictícios.** Este repositório usa uma base gerada artificialmente (`gerar_dados_exemplo.py`). Nenhum dado real de clientes, técnicos ou da empresa está versionado aqui.

![Visão geral](docs/dashboard_visao_geral.png)
![Assuntos por técnico e por cidade](docs/dashboard_assuntos.png)

## O que o painel mostra

- **Indicadores do topo:** total de O.S., média por dia, técnicos, cidade com mais O.S. e dia de pico.
- **O.S. finalizadas por dia** (área com linha de média e destaque do pico).
- **Clientes por cidade** (rosca) e **clientes por técnico** em cada cidade.
- **O.S. por técnico** e **O.S. por 1.000 clientes**.
- **O.S. por assunto e por técnico** e **tipos de O.S. por cidade**, em barras empilhadas, com filtro interativo de assuntos (adicionar, remover, mostrar todos ou limpar) e legenda clicável.

## Tecnologias

Python · pandas · Plotly · Streamlit

## Como executar

```bash
pip install -r requirements.txt
python -m streamlit run dashboard_os.py
```

Sem nenhuma configuração, o painel abre com os dados fictícios de `dados/exemplo_os.xlsx`.

## Como o projeto protege dados sensíveis

| O que | Onde fica | Vai para o Git? |
|---|---|---|
| Dados de exemplo (fictícios) | `dados/exemplo_os.xlsx` | Sim |
| Configuração de exemplo (fictícia) | `config.exemplo.json` | Sim |
| Planilha real | `dados/` (qualquer outro arquivo) | **Não** (`.gitignore`) |
| Configuração real (clientes por cidade, técnicos) | `config.local.json` | **Não** (`.gitignore`) |

Para usar com dados reais, **apenas no seu computador**:

1. Copie `config.exemplo.json` para `config.local.json` e preencha com os valores reais, apontando `arquivo_dados` para a sua planilha.
2. Se precisar limpar a planilha bruta: `python tratar_dados.py bruto.xlsx dados/os_tratado.xlsx`. Esse script remove colunas sensíveis (`colunas_remover`, como bairro e referência, que podem conter endereços) e aplica as correções de grafia definidas na configuração.
3. Rode o painel normalmente. O selo no topo mostra "AO VIVO" com dados reais e "DEMO · DADOS FICTÍCIOS" com os de exemplo.

## Estrutura

```
dashboard_os.py          # painel (Streamlit + Plotly)
tratar_dados.py          # limpeza dos dados brutos
gerar_dados_exemplo.py   # gera a base fictícia (semente fixa)
config.exemplo.json      # configuração fictícia
dados/exemplo_os.xlsx    # dados fictícios
.streamlit/config.toml   # tema escuro
docs/                    # capturas de tela
```

## Licença

MIT. Veja `LICENSE`.
