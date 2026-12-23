"""Exemplo de tratamento de dados: limpa a planilha bruta e grava a aba "Dados tratados".

Uso:  python tratar_dados.py relatorio_bruto.xlsx dados/os_tratado.xlsx
As regras de correção (cidades, bairros) e as colunas sensíveis a remover vêm do config
(config.local.json, se existir; senão config.exemplo.json).
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).parent
local = RAIZ / "config.local.json"
cfg = json.loads((local if local.exists() else RAIZ / "config.exemplo.json").read_text(encoding="utf-8"))


def limpar_texto(v):
    return re.sub(r"\s+", " ", str(v)).strip() or None if pd.notna(v) else None


def tratar(origem: str, destino: str) -> pd.DataFrame:
    df = pd.read_excel(origem)
    df = df.dropna(axis=1, how="all")                                   # colunas 100% vazias
    for col in df.select_dtypes(include=["object", "string"]):
        df[col] = df[col].map(limpar_texto)                             # espaços extras
    for col, mapa in cfg.get("correcoes", {}).items():                  # grafias padronizadas
        if col in df:
            df[col] = df[col].replace(mapa)
    if "ID Atendimento" in df:
        df["ID Atendimento"] = df["ID Atendimento"].replace(0, pd.NA)   # 0 = sem vínculo
    df = df.drop(columns=[c for c in cfg.get("colunas_remover", []) if c in df])  # dados sensíveis
    df = df.drop_duplicates("ID") if "ID" in df else df
    Path(destino).parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(destino) as w:
        df.to_excel(w, sheet_name="Dados tratados", index=False)
    return df


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(len(tratar(sys.argv[1], sys.argv[2])), "linhas tratadas")
