"""Gera as figuras do relatorio a partir dos dados brutos (mesmas funcoes de analise do painel).

Uso: dashboard/.venv/bin/python scripts/figuras_relatorio.py
Le DATABASE_URL_RO de dashboard/.env. Grava PDFs vetoriais em relatorio/figuras/.
As figuras so contem agregados e escores anonimos.
"""
from __future__ import annotations

import sys
import textwrap
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "dashboard"))
sys.path.insert(0, str(ROOT / "scripts"))
warnings.filterwarnings("ignore")

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import analysis as an  # noqa: E402
import monitor  # noqa: E402
from charts import CORES  # noqa: E402
from data_source import load_raw  # noqa: E402
from envfile import load_env  # noqa: E402

load_env(ROOT / "dashboard" / ".env")
OUT = ROOT / "relatorio" / "figuras"
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})

q = an.load_questionnaire()
todos = an.classify(load_raw(), q)
validos = todos[todos["valida"]]
sc = an.add_scores(validos, q)
itens = an.item_map(q)


def rot(iid, v):
    return next((o["label"] for o in itens[iid]["options"] if o["value"] == v), str(v))


def likert():
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 5.6), sharex=True)
    for ax, (key, c) in zip(axes, q["constructs"].items()):
        d = an.diverging(validos, q, c["items"]).set_index("item")
        for y, iid in enumerate(d.index):
            p = {v: d.loc[iid, str(v)] for v in range(1, 6)}
            esq = -(p[3] / 2)
            for v in (2, 1):  # discordo: para a esquerda a partir do neutro
                esq -= p[v]
                ax.barh(y, p[v], left=esq, color=CORES[str(v)], height=0.6)
            ax.barh(y, p[3], left=-p[3] / 2, color=CORES["3"], height=0.6)
            dir_ = p[3] / 2
            for v in (4, 5):
                ax.barh(y, p[v], left=dir_, color=CORES[str(v)], height=0.6)
                dir_ += p[v]
        ax.set_yticks(range(len(d)))
        ax.set_yticklabels(list(d.index))
        ax.invert_yaxis()
        ax.axvline(0, color="#444", lw=0.8)
        ax.set_title(c["label"] + " (Q17 como respondido)" if key == "dependencia" else c["label"], loc="left", fontsize=10)
    axes[1].set_xlabel("% de respostas (neutro centrado em zero)")
    labels = [rot(c_items[0], v) for c_items in [q["constructs"]["confianca"]["items"]] for v in range(1, 6)]
    handles = [plt.Rectangle((0, 0), 1, 1, color=CORES[str(v)]) for v in range(1, 6)]
    fig.legend(handles, labels, ncol=5, loc="lower center", frameon=False, fontsize=8)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(OUT / "likert.pdf")
    plt.close(fig)


def caixa(df, x, y, ordem, rotulos, ylabel, nome, titulo):
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    dados = [df.loc[df[x] == g, y].dropna().values for g in ordem]
    ax.boxplot(dados, showfliers=False, widths=0.5, medianprops={"color": "#b2182b", "lw": 1.5})
    rng = np.random.default_rng(1)
    for i, d in enumerate(dados, 1):
        ax.scatter(i + rng.uniform(-0.12, 0.12, len(d)), d, s=12, color="#2166ac", alpha=0.6, zorder=3)
    ax.set_xticks(range(1, len(ordem) + 1))
    ax.set_xticklabels([f"{textwrap.fill(r, 13)}\n(n = {len(d)})" for r, d in zip(rotulos, dados)])
    ax.set_ylabel(ylabel)
    ax.set_ylim(0.8, 5.2)
    ax.set_title(titulo, loc="left", fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / nome)
    plt.close(fig)


def por_dia():
    dias = monitor.local(todos["created_at"]).dt.strftime("%d/%m").value_counts()
    ordem = sorted(dias.index, key=lambda s: (s[3:], s[:2]))
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    ax.bar(ordem, [dias[d] for d in ordem], color="#4a5565")
    for i, d in enumerate(ordem):
        ax.text(i, dias[d] + 0.3, str(dias[d]), ha="center", fontsize=8)
    ax.axvline(ordem.index("23/11") + 0.5, color="#b2182b", ls="--", lw=1)
    ax.text(ordem.index("23/11") + 0.55, max(dias) * 0.95, "fim previsto (23/11)", color="#b2182b", fontsize=8)
    ax.set_ylabel("respostas recebidas")
    fig.tight_layout()
    fig.savefig(OUT / "por_dia.pdf")
    plt.close(fig)


likert()
o6 = [o["value"] for o in itens["Q6"]["options"]]
caixa(sc, "Q6", "confianca", o6, [rot("Q6", v) for v in o6], "escore de confiança (1–5)", "qp1.pdf",
      "QP1: confiança por frequência de uso de IA")
o3 = [o["value"] for o in itens["Q3"]["options"]]
caixa(sc, "Q3", "dependencia", o3, [rot("Q3", v) for v in o3], "escore de dependência (1–5)", "qp2.pdf",
      "QP2: dependência por período do curso")
por_dia()
print("figuras em", OUT, sorted(p.name for p in OUT.iterdir()))
