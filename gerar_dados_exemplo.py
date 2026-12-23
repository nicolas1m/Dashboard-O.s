"""Gera dados 100% fictícios (semente fixa) para demonstrar o dashboard sem expor dados reais."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).parent
cfg = json.loads((RAIZ / "config.exemplo.json").read_text(encoding="utf-8"))
rng = np.random.default_rng(42)

clientes = cfg["clientes_por_cidade"]
tecnicos = cfg["tecnicos_por_cidade"]
assuntos = [
    "INSTALAÇÃO COM ROTEADOR COMODATO", "INSTALAÇÃO SEM ROTEADOR", "ONU EM LOS", "SEM CONEXÃO",
    "ANÁLISE LOCAL", "ANÁLISE REMOTA", "MUDANÇA DE ENDEREÇO", "CABO ROMPIDO OU COM DEFEITO",
    "REATIVAÇÃO", "TROCA DE EQUIPAMENTO", "ADICIONAR CABO", "PPPoE DESCONECTADO", "MIGRAÇÃO DE PLANO",
    "FIBRA ATENUADA", "INFRAESTRUTURA LOCAL", "REPARO NA INFRAESTRUTURA", "QUEDAS NA CONEXÃO",
    "LENTIDÃO", "TROCA DE SENHA WI-FI", "VERIFICAR WI-FI", "CONFIGURAR ROTEADOR", "PROBLEMA DE REDE",
    "MANUTENÇÃO DE REDE", "TROCA DE SPLITTER", "AQUISIÇÃO DE ROTEADOR", "RETIRADA DE EQUIPAMENTOS",
]
peso_ass = 1 / np.arange(1, len(assuntos) + 1) ** 0.9
peso_ass /= peso_ass.sum()
peso_cid = np.array(list(clientes.values()), float) ** 0.8
peso_cid /= peso_cid.sum()
peso_tec = dict(zip(tecnicos, [.14, .12, .10, .09, .09, .08, .07, .07, .06, .05, .04, .04, .01]))

N = 1100
cidades = rng.choice(list(clientes), size=N, p=peso_cid)
tecs = []
for c in cidades:
    cand = [t for t, cs in tecnicos.items() if c in cs]
    p = np.array([peso_tec[t] for t in cand]); tecs.append(rng.choice(cand, p=p / p.sum()))

dias = pd.date_range("2026-11-01", "2026-11-30")
peso_dia = np.array([0.15 if d.dayofweek == 6 else (0.5 if d.dayofweek == 5 else 1.0) for d in dias])
dia = rng.choice(dias, size=N, p=peso_dia / peso_dia.sum())
inicio = pd.to_datetime(dia) + pd.to_timedelta(rng.integers(8 * 60, 17 * 60, N), unit="m")
fechamento = inicio + pd.to_timedelta(np.clip(rng.lognormal(4.0, 0.5, N), 15, 400).astype(int), unit="m")
abertura = inicio - pd.to_timedelta(rng.integers(30, 48 * 60, N), unit="m")

df = pd.DataFrame({
    "ID": 0, "Abertura": abertura, "Assunto": rng.choice(assuntos, size=N, p=peso_ass), "Cidade": cidades,
    "Colaborador": tecs, "Início": inicio, "Fechamento": fechamento,
}).sort_values("Abertura").reset_index(drop=True)
df["ID"] = 100001 + df.index
with pd.ExcelWriter(RAIZ / "dados" / "exemplo_os.xlsx") as w:
    df.to_excel(w, sheet_name="Dados tratados", index=False)
print(len(df), "linhas fictícias geradas")
