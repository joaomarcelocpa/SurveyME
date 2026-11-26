"""Figuras Plotly compartilhadas pelo painel e pela apresentacao estatica."""
from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

import analysis as an

CORES = {"1": "#b2182b", "2": "#ef8a62", "3": "#cfcfcf", "4": "#67a9cf", "5": "#2166ac"}


# dica do mouse grande e com contraste, para ser lida na projecao
DICA = dict(bgcolor="#ffffff", bordercolor="#1d1b16", font=dict(size=20, color="#1d1b16"))
DICA_BARRA = "<b>%{y}</b> respostas<br>%{x}<extra></extra>"


def rotulo(q: dict, iid: str, v) -> str:
    for o in an.item_map(q)[iid].get("options", []):
        if o["value"] == v:
            return o["label"]
    return str(v)


def fig_diverging(df: pd.DataFrame, q: dict, iids: list[str]) -> go.Figure | None:
    d = an.diverging(df, q, iids)
    if d.empty:
        return None
    escala = an.item_map(q)[iids[0]]["options"]
    fig = go.Figure()
    for v in ["1", "2", "3", "4", "5"]:
        if v == "3":
            base, largura = -d["3"] / 2, d["3"]
        elif v in ("1", "2"):
            off = d["3"] / 2 + (d["2"] if v == "1" else 0)
            base, largura = -(off + d[v]), d[v]
        else:
            off = d["3"] / 2 + (d["4"] if v == "5" else 0)
            base, largura = off, d[v]
        nome = next(o["label"] for o in escala if str(o["value"]) == v)
        fig.add_bar(y=d["item"], x=largura, base=base, orientation="h", name=nome, marker_color=CORES[v],
                    customdata=d[v], hovertemplate="%{y}: %{customdata:.0f}%<extra>" + nome + "</extra>")
    fig.update_layout(barmode="overlay", xaxis_title="% de respostas", yaxis=dict(autorange="reversed"),
                      height=70 + 55 * len(d), legend_orientation="h", margin=dict(l=10, r=10, t=10, b=10))
    fig.add_vline(x=0, line_color="#444")
    return fig


def legenda_grande(fig: go.Figure, rotulos: dict[str, str]) -> go.Figure:
    """Para projecao: legenda grande, centralizada e afastada do grafico; frases curtas no eixo."""
    itens = list(fig.data[0].y)
    fig.update_layout(font=dict(size=16), height=110 + 40 * len(itens), margin=dict(l=10, r=10, t=70, b=10),
                      legend=dict(orientation="h", x=0.5, xanchor="center", y=1.08, yanchor="bottom", font=dict(size=18),
                                  traceorder="normal"), hoverlabel=DICA)
    fig.update_yaxes(tickvals=itens, ticktext=[rotulos.get(i, i) for i in itens], automargin=True)
    return fig


def fig_box(dd: pd.DataFrame, x: str, y: str, titulo_y: str, ordem: list[str] | None = None,
            titulo_x: str | None = None) -> go.Figure:
    fig = px.box(dd, x=x, y=y, points="all", labels={y: titulo_y, x: titulo_x or x.capitalize()},
                 category_orders={x: ordem} if ordem else None)
    # o Plotly so mostra os termos da caixa em ingles: a caixa deixa de responder ao mouse
    # e uma barra invisivel por grupo exibe um resumo unico em portugues
    fig.update_traces(hoveron="points", hovertemplate="Estudante: nota <b>%{y:.2f}</b><extra></extra>")
    for grupo in ordem or list(dd[x].unique()):
        v = dd.loc[dd[x] == grupo, y].dropna()
        if v.empty:
            continue
        n = lambda valor: f"{valor:.2f}".replace(".", ",")
        # mesmo calculo de quartis do Plotly, para a dica bater com o desenho
        q1, med, q3 = (v.quantile(p, interpolation="hazen") for p in (0.25, 0.5, 0.75))
        quem = f"<b>{grupo}</b> ({len(v)} {'estudante' if len(v) == 1 else 'estudantes'})"
        texto = (f"{quem}<br>Mediana: {n(med)}<br>Metade do grupo: entre {n(q1)} e {n(q3)}<br>"
                 f"Menor: {n(v.min())} · Maior: {n(v.max())}<extra></extra>")
        fig.add_bar(x=[grupo], base=[v.min()], y=[max(v.max() - v.min(), 0.1)], width=0.5, opacity=0,
                    hovertemplate=texto, showlegend=False)
    fig.update_layout(margin=dict(l=10, r=10, t=10, b=10), height=340, font=dict(size=16), hoverlabel=DICA,
                      separators=",.", hovermode="closest")
    return fig


def fig_alfa(alfas: dict[str, float]) -> go.Figure:
    """Medidor de 0 a 1 com a linha do minimo aceitavel (0,70)."""
    nomes, valores = list(alfas), list(alfas.values())
    fig = go.Figure(go.Bar(x=valores, y=nomes, orientation="h", width=0.5,
                           marker_color=["#2e7d32" if v >= 0.7 else "#e08a00" for v in valores],
                           text=[f"{v:.2f}".replace(".", ",") for v in valores], textposition="outside",
                           textfont=dict(size=20), hoverinfo="skip"))
    fig.add_vline(x=0.7, line_dash="dash", line_width=3, line_color="#888", annotation_text="mínimo aceitável: 0,70",
                  annotation_position="top", annotation_font_size=16)
    fig.update_layout(margin=dict(l=10, r=10, t=40, b=10), height=80 + 80 * len(nomes), font=dict(size=17),
                      xaxis=dict(range=[min(0, *valores), 1.08], title="0 = não combinam · 1 = combinam totalmente"),
                      yaxis=dict(autorange="reversed", automargin=True))
    return fig


def fig_dupla_barras(a: pd.Series, ta: str, b: pd.Series, tb: str) -> go.Figure:
    fig = make_subplots(rows=1, cols=2, subplot_titles=(ta, tb))
    fig.add_trace(go.Bar(x=list(a.index), y=list(a.values), marker_color="#4a5565", showlegend=False, hovertemplate=DICA_BARRA), row=1, col=1)
    fig.add_trace(go.Bar(x=list(b.index), y=list(b.values), marker_color="#9a5b00", showlegend=False, hovertemplate=DICA_BARRA), row=1, col=2)
    fig.update_layout(margin=dict(l=10, r=10, t=40, b=10), height=340, hoverlabel=DICA)
    return fig
