"""Painel de Ordens de Serviço (tema escuro) — Streamlit + pandas + Plotly.

Como rodar:
    pip install -r requirements.txt
    python -m streamlit run dashboard_os.py
Sem configuração, usa os dados fictícios de dados/exemplo_os.xlsx.
Para usar dados reais, veja o README (config.local.json, que não vai para o Git).
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

RAIZ = Path(__file__).parent


def ler_config() -> dict:
    """Usa config.local.json (dados reais, fora do Git) se existir; senão, config.exemplo.json (fictício)."""
    local = RAIZ / "config.local.json"
    usado = local if local.exists() else RAIZ / "config.exemplo.json"
    cfg = json.loads(usado.read_text(encoding="utf-8"))
    cfg["_demo"] = usado.name != "config.local.json"
    return cfg


CFG = ler_config()
ARQUIVO = RAIZ / CFG["arquivo_dados"]
ABA = CFG["aba"]
CLIENTES = CFG["clientes_por_cidade"]    # clientes por cidade
TECNICOS = CFG["tecnicos_por_cidade"]    # cidades que cada técnico atende
MESES = ["", "JANEIRO", "FEVEREIRO", "MARÇO", "ABRIL", "MAIO", "JUNHO", "JULHO", "AGOSTO",
         "SETEMBRO", "OUTUBRO", "NOVEMBRO", "DEZEMBRO"]

# paleta (tema escuro com cores neon)
CIANO, ROXO, LARANJA, VERDE, AMARELO = "#22d3ee", "#8b5cf6", "#fb923c", "#34d399", "#fbbf24"
PALETA = [CIANO, ROXO, LARANJA, VERDE, AMARELO, "#f472b6", "#60a5fa"]
CORES_ASSUNTO = px.colors.qualitative.Light24 + px.colors.qualitative.Vivid + px.colors.qualitative.Set3

st.set_page_config(page_title="Painel de O.S.", page_icon="📡", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stApp { font-family: 'Inter', system-ui, sans-serif; }
.stApp { background: radial-gradient(1200px 600px at 10% -10%, #10204a 0%, #070d1f 55%) fixed; color: #e2e8f0; }
header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }
.block-container { padding-top: 1.2rem; max-width: 1500px; }
div[class*="st-key-card_"] {
  background: linear-gradient(180deg, #0f1a38 0%, #0b1330 100%); border: 1px solid #1c2c55 !important;
  border-radius: 14px; box-shadow: 0 4px 24px rgba(0,0,0,.35); padding: 14px 16px;
}
.topo { display:flex; flex-wrap:wrap; gap:14px; align-items:center; justify-content:space-between;
  background: linear-gradient(180deg,#0f1a38,#0b1330); border:1px solid #1c2c55; border-radius:14px;
  padding:14px 20px; margin-bottom:14px; box-shadow:0 4px 24px rgba(0,0,0,.35); }
.marca b { font-size:20px; letter-spacing:.5px; color:#f8fafc; display:block; }
.marca span { font-size:10px; letter-spacing:2px; color:#22d3ee; font-weight:600; }
.live { font-size:10px; font-weight:700; color:#34d399; border:1px solid #34d39966; background:#34d3991a;
  padding:2px 8px; border-radius:20px; margin-left:8px; vertical-align:middle; letter-spacing:1px; }
.kpis { display:flex; flex-wrap:wrap; gap:26px; }
.kpi small { display:block; font-size:10px; letter-spacing:1.4px; color:#94a3b8; font-weight:600; text-transform:uppercase; }
.kpi b { font-size:22px; font-weight:800; color:#f8fafc; margin-right:6px; }
.kpi i { font-style:normal; font-size:10px; font-weight:700; padding:2px 7px; border-radius:20px; }
.c1 { color:#22d3ee; background:#22d3ee1f; } .c2 { color:#8b5cf6; background:#8b5cf61f; }
.c3 { color:#fb923c; background:#fb923c1f; } .c4 { color:#34d399; background:#34d3991f; }
.data { border:1px solid #2a3b6e; border-radius:10px; padding:8px 14px; font-size:12px; font-weight:700; color:#e2e8f0; letter-spacing:1px; }
.ct { font-size:13px; font-weight:700; letter-spacing:1.2px; color:#f1f5f9; text-transform:uppercase; }
.cs { font-size:11px; color:#7b8bb0; margin:2px 0 6px; }
div[data-testid="stMarkdownContainer"] table.t { width:100%; border-collapse:collapse; font-size:12px; border:0 !important; }
.stMarkdown table.t th, .stMarkdown table.t td { border:0 !important; border-bottom:1px solid #14214a !important; }
table.t th { text-align:left; color:#7b8bb0; font-size:10px; letter-spacing:1.2px; text-transform:uppercase; font-weight:600; padding:8px 6px; border-bottom:1px solid #1c2c55; }
table.t td { padding:9px 6px; border-bottom:1px solid #14214a; color:#dbe4f5; }
table.t td.n, table.t th.n { text-align:right; }
.pill { display:inline-block; font-size:11px; font-weight:700; padding:3px 10px; border-radius:20px; border:1px solid; }
.p1 { color:#22d3ee; border-color:#22d3ee66; background:#22d3ee14; } .p3 { color:#fb923c; border-color:#fb923c66; background:#fb923c14; }
.p2 { color:#8b5cf6; border-color:#8b5cf666; background:#8b5cf614; }
.rodape { text-align:center; font-size:10px; letter-spacing:1.5px; color:#51628c; margin-top:10px; }
/* widgets */
span[data-baseweb="tag"] { background:#22d3ee1f !important; border:1px solid #22d3ee55; color:#a5f3fc !important; border-radius:8px; }
div[data-baseweb="select"] > div { background:#0a1230 !important; border-color:#1c2c55 !important; }
.stButton button { background:#0a1230; color:#a5f3fc; border:1px solid #22d3ee55; border-radius:10px; }
.stButton button:hover { border-color:#22d3ee; color:#fff; background:#12214d; }
label, [data-testid="stCaptionContainer"] { color:#8fa0c6 !important; }
[data-testid="stAlert"] { background:#0a1230; border:1px solid #1c2c55; }
</style>
""", unsafe_allow_html=True)


def br(n, casas=0):
    """Formata número no padrão brasileiro (1.234,5)."""
    return f"{n:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


@st.cache_data
def carregar(fonte) -> pd.DataFrame:
    df = pd.read_excel(fonte, sheet_name=ABA)
    for c in ["Abertura", "Início", "Fechamento"]:
        df[c] = pd.to_datetime(df[c])
    return df


def escuro(fig, altura, **layout):
    """Aplica o visual escuro padrão aos gráficos."""
    layout.setdefault("margin", dict(l=10, r=10, t=10, b=10))
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#cbd5e1", family="Inter, sans-serif", size=12), separators=",.", height=altura,
        **layout,
    )
    fig.update_xaxes(gridcolor="rgba(148,163,184,.12)", zerolinecolor="rgba(148,163,184,.2)")
    fig.update_yaxes(gridcolor="rgba(148,163,184,.12)", zerolinecolor="rgba(148,163,184,.2)")
    return fig


def titulo(t, sub=""):
    st.markdown(f'<div class="ct">{t}</div><div class="cs">{sub}</div>', unsafe_allow_html=True)


# ---------- dados ----------
if ARQUIVO.exists():
    df = carregar(ARQUIVO)
else:
    enviado = st.file_uploader("Envie a planilha tratada (.xlsx)", type="xlsx")
    if enviado is None:
        st.stop()
    df = carregar(enviado)

df["Técnico"] = df["Colaborador"].str.title().str.split().str[:2].str.join(" ")
total = len(df)
por_cidade = df["Cidade"].value_counts()
por_tecnico = df["Técnico"].value_counts()
por_dia = df.groupby(df["Fechamento"].dt.date).size()
dia_pico = por_dia.idxmax()
mes = df["Fechamento"].max()

# ---------- topo ----------
kpis = [
    ("Total de O.S.", br(total), "MÊS", "c1"),
    ("Média por dia", br(total / len(por_dia), 1), "DIAS COM O.S.", "c2"),
    ("Técnicos", str(df["Técnico"].nunique()), "EQUIPE", "c4"),
    ("Cidade com mais O.S.", por_cidade.index[0], f"{por_cidade.iloc[0] / total:.0%}".replace(".", ","), "c3"),
    ("Dia de pico", f"{dia_pico:%d/%m}", f"{por_dia.max()} O.S.", "c1"),
]
selo = "DEMO · DADOS FICTÍCIOS" if CFG["_demo"] else "AO VIVO"
kpi_html = "".join(f'<div class="kpi"><small>{a}</small><b>{b}</b><i class="{d}">{c}</i></div>' for a, b, c, d in kpis)
st.markdown(
    f'<div class="topo"><div class="marca"><b>PAINEL DE ORDENS DE SERVIÇO<span class="live">{selo}</span></b>'
    f'<span>EQUIPE TÉCNICA · PROVEDOR DE INTERNET</span></div>'
    f'<div class="kpis">{kpi_html}</div><div class="data">{MESES[mes.month]} {mes.year}</div></div>',
    unsafe_allow_html=True,
)

# ---------- linha 1: O.S. por dia + clientes por cidade ----------
col_a, col_b = st.columns([2, 1])
with col_a:
    with st.container(border=True, key="card_1"):
        titulo("O.S. finalizadas por dia", "Volume diário de ordens finalizadas no período")
        x = [d.strftime("%d/%m") for d in por_dia.index]
        fig = go.Figure(go.Scatter(
            x=x, y=por_dia.values, mode="lines+markers", line=dict(color=CIANO, width=3, shape="spline", smoothing=0.5),
            marker=dict(size=7, color="#0b1330", line=dict(color=CIANO, width=2)),
            fill="tozeroy", fillcolor="rgba(34,211,238,0.14)",
            hovertemplate="%{x}: %{y} O.S.<extra></extra>",
        ))
        fig.add_hline(y=por_dia.mean(), line=dict(color="#64748b", dash="dot"),
                      annotation_text=f"média {br(por_dia.mean(), 1)}", annotation_font_color="#94a3b8")
        fig.add_annotation(x=dia_pico.strftime("%d/%m"), y=por_dia.max(), text=f"<b>PICO: {por_dia.max()}</b>",
                           showarrow=True, arrowcolor=CIANO, ay=-34, bgcolor="#0b1330", bordercolor=CIANO,
                           font=dict(color=CIANO, size=11))
        fig = escuro(fig, 330, yaxis=dict(range=[0, por_dia.max() * 1.3]), margin=dict(l=10, r=10, t=10, b=30))
        fig.update_xaxes(tickangle=-45, tickfont=dict(size=10))
        st.plotly_chart(fig, width="stretch", theme=None)
with col_b:
    with st.container(border=True, key="card_2"):
        titulo("Clientes por cidade", "Distribuição da base de clientes")
        cli = pd.Series(CLIENTES).sort_values(ascending=False)
        fig = go.Figure(go.Pie(
            labels=cli.index, values=cli.values, hole=0.64, sort=False,
            marker=dict(colors=PALETA, line=dict(color="#0b1330", width=2)),
            text=[f"{v / cli.sum():.1%}".replace(".", ",") if v / cli.sum() > 0.04 else "" for v in cli.values],
            textinfo="text", textfont=dict(size=11),
            hovertemplate="%{label}: %{value:,.0f} clientes (%{percent})<extra></extra>",
        ))
        fig.add_annotation(text=f"<b>{br(cli.sum())}</b><br><span style='font-size:11px;color:#94a3b8'>clientes</span>",
                           showarrow=False, font=dict(size=22, color="#f8fafc"))
        fig = escuro(fig, 330, legend=dict(font=dict(size=11), y=0.5))
        st.plotly_chart(fig, width="stretch", theme=None)

# ---------- linha 2: técnicos, clientes por técnico, O.S. x clientes ----------
tec_cidade = {c: [t for t, cs in TECNICOS.items() if c in cs] for c in CLIENTES}
n_tec = pd.Series({c: len(v) for c, v in tec_cidade.items()})
por_tec = np.floor(cli / n_tec[cli.index].astype(float).replace(0, np.nan) + 0.5)  # .5 para cima; NaN se não há técnico

c1, c2, c3 = st.columns(3)
with c1:
    with st.container(border=True, key="card_3"):
        titulo("O.S. por técnico", "Quantidade de ordens realizadas")
        s = por_tecnico.sort_values()
        fig = go.Figure(go.Bar(
            x=s.values, y=s.index, orientation="h", marker_color=CIANO,
            text=[f"{v}  ({v / total:.0%})" for v in s.values], textposition="outside", cliponaxis=False,
            hovertemplate="%{y}: %{x} O.S.<extra></extra>",
        ))
        st.plotly_chart(escuro(fig, 400, margin=dict(l=10, r=70, t=10, b=10), xaxis=dict(visible=False)), width="stretch", theme=None)
with c2:
    with st.container(border=True, key="card_4"):
        titulo("Clientes por técnico", "Clientes de cada cidade ÷ técnicos que a atendem")
        ordem = por_tec.dropna().sort_values().index
        fig = go.Figure(go.Bar(
            x=por_tec[ordem].values, y=ordem, orientation="h", marker_color=ROXO,
            text=[f"{br(por_tec[c])}  ·  {n_tec[c]} téc." for c in ordem], textposition="outside", cliponaxis=False,
            hovertemplate="%{y}: %{x} clientes por técnico<extra></extra>",
        ))
        st.plotly_chart(escuro(fig, 400, margin=dict(l=10, r=100, t=10, b=10), xaxis=dict(visible=False)), width="stretch", theme=None)
with c3:
    with st.container(border=True, key="card_5"):
        titulo("O.S. x clientes", "Ordens de serviço para cada 1.000 clientes")
        linhas = ""
        for c in cli.index:
            os_c = int(por_cidade.get(c, 0))
            linhas += (f'<tr><td>{c}</td><td class="n">{br(os_c)}</td><td class="n">{br(cli[c])}</td>'
                       f'<td class="n"><span class="pill p3">{br(os_c / cli[c] * 1000)}</span></td></tr>')
        st.markdown(
            '<table class="t"><tr><th>Cidade</th><th class="n">O.S.</th><th class="n">Clientes</th>'
            f'<th class="n">Por 1.000</th></tr>{linhas}</table>', unsafe_allow_html=True)

# ---------- técnicos por cidade (tabela) ----------
with st.container(border=True, key="card_6"):
    titulo("Técnicos por cidade", "Quem atende cada cidade e a carga de clientes por técnico")
    linhas = ""
    for c in cli.index:
        linhas += (f'<tr><td>{c}</td><td class="n">{br(cli[c])}</td><td class="n">{n_tec[c]}</td>'
                   f'<td class="n"><span class="pill p2">{br(por_tec[c]) if pd.notna(por_tec[c]) else "–"}</span></td><td>{", ".join(tec_cidade[c])}</td></tr>')
    st.markdown(
        '<table class="t"><tr><th>Cidade</th><th class="n">Clientes</th><th class="n">Técnicos</th>'
        f'<th class="n">Clientes por técnico</th><th>Quem atende</th></tr>{linhas}</table>', unsafe_allow_html=True)

# ---------- O.S. por assunto e por técnico ----------
ordem_assuntos = df["Assunto"].value_counts().index.tolist()  # do maior para o menor
mapa_cores = {a: CORES_ASSUNTO[i % len(CORES_ASSUNTO)] for i, a in enumerate(ordem_assuntos)}

if "assuntos_sel" not in st.session_state:
    st.session_state["assuntos_sel"] = ordem_assuntos


def _todos():
    st.session_state["assuntos_sel"] = ordem_assuntos


def _limpar():
    st.session_state["assuntos_sel"] = []


with st.container(border=True, key="card_7"):
    titulo("O.S. por assunto e por técnico", "Barras empilhadas · filtre os assuntos ou clique na legenda")
    b1, b2, _ = st.columns([1, 1, 6])
    b1.button("Mostrar todos", on_click=_todos)
    b2.button("Limpar", on_click=_limpar)
    escolhidos = st.multiselect(
        "Assuntos exibidos (remova ou adicione para filtrar os gráficos)",
        options=ordem_assuntos, key="assuntos_sel",
    )
    if not escolhidos:
        st.info("Nenhum assunto selecionado. Escolha ao menos um ou clique em Mostrar todos.")
    else:
        base = df[df["Assunto"].isin(escolhidos)]
        ordem_tec = base["Técnico"].value_counts().index.tolist()  # maior no topo
        ordem_ass = [a for a in ordem_assuntos if a in escolhidos]
        cruz = base.groupby(["Técnico", "Assunto"]).size().reset_index(name="O.S.")
        fig = px.bar(cruz, x="O.S.", y="Técnico", color="Assunto", orientation="h",
                     category_orders={"Técnico": ordem_tec, "Assunto": ordem_ass}, color_discrete_map=mapa_cores)
        for tec, tot in base["Técnico"].value_counts().items():
            fig.add_annotation(x=tot, y=tec, text=f" <b>{tot}</b>", showarrow=False, xanchor="left",
                               font=dict(color="#f8fafc"))
        fig = escuro(fig, max(520, 42 * len(ordem_tec) + 120), barmode="stack", yaxis_title=None,
                     xaxis_title="Quantidade de O.S.", margin=dict(l=10, r=10, t=10, b=40),
                     legend=dict(title="Assunto", font=dict(size=10)))
        st.caption(f"{len(base)} O.S. em {len(escolhidos)} assunto(s) selecionado(s).")
        st.plotly_chart(fig, width="stretch", theme=None)

# ---------- Tipos de O.S. por cidade ----------
with st.container(border=True, key="card_8"):
    titulo("Tipos de O.S. por cidade", "Usa o mesmo filtro de assuntos do gráfico anterior")
    if not escolhidos:
        st.info("Selecione ao menos um assunto no filtro acima para ver este gráfico.")
    else:
        bc = df[df["Assunto"].isin(escolhidos) & df["Cidade"].notna()]
        cruz_c = bc.groupby(["Cidade", "Assunto"]).size().reset_index(name="O.S.")
        ordem_c = bc["Cidade"].value_counts().index.tolist()
        fig = px.bar(cruz_c, x="O.S.", y="Cidade", color="Assunto", orientation="h",
                     category_orders={"Cidade": ordem_c, "Assunto": [a for a in ordem_assuntos if a in escolhidos]},
                     color_discrete_map=mapa_cores)
        for cid, tot in bc["Cidade"].value_counts().items():
            fig.add_annotation(x=tot, y=cid, text=f" <b>{tot}</b>", showarrow=False, xanchor="left",
                               font=dict(color="#f8fafc"))
        fig = escuro(fig, 520, barmode="stack", yaxis_title=None, xaxis_title="Quantidade de O.S.",
                     margin=dict(l=10, r=10, t=10, b=40), legend=dict(title="Assunto", font=dict(size=10)))
        st.caption(f"{len(bc)} O.S. em {len(escolhidos)} assunto(s). O.S. sem cidade informada não entram.")
        st.plotly_chart(fig, width="stretch", theme=None)

st.markdown(f'<div class="rodape">DADOS: RELATÓRIO DE O.S. · FECHAMENTOS DE {df["Fechamento"].min():%d/%m/%Y} A '
            f'{df["Fechamento"].max():%d/%m/%Y}</div>', unsafe_allow_html=True)
