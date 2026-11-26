"""Dica do mouse dos graficos."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import charts  # noqa: E402


def test_dica_do_mouse_legivel_e_sem_nome_interno():
    a = pd.Series({"1º ao 4º período": 25, "5º ao 8º período": 22})
    for fig in (charts.fig_dupla_barras(a, "Período", a, "Frequência"),):
        assert fig.layout.hoverlabel.font.size >= 18
        assert fig.layout.hoverlabel.bgcolor and fig.layout.hoverlabel.font.color
        for barra in fig.data:
            assert "<extra></extra>" in barra.hovertemplate


def test_boxplot_mostra_uma_unica_dica_em_portugues():
    dd = pd.DataFrame({"grupo": ["A"] * 5 + ["B"], "nota": [1.25, 2.25, 2.875, 3.75, 4.75, 2.75]})
    fig = charts.fig_box(dd, "grupo", "nota", "Nota", ["A", "B"])
    caixas = [t for t in fig.data if t.type == "box"]
    dicas = [t for t in fig.data if t.type == "bar"]
    assert all(t.hoveron == "points" and "Estudante" in t.hovertemplate for t in caixas)
    assert len(dicas) == 2
    texto = dicas[0].hovertemplate
    for trecho in ("A</b> (5 estudantes)", "Mediana: 2,88", "Metade do grupo: entre 2,00 e 4,00", "Menor: 1,25 · Maior: 4,75"):
        assert trecho in texto
    assert "(1 estudante)" in dicas[1].hovertemplate
