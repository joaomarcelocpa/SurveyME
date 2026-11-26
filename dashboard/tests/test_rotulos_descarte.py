"""Motivos de descarte com rotulos claros e uma contagem por resposta."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import analysis as an  # noqa: E402


def test_tabela_conta_cada_resposta_uma_vez_com_rotulo_claro():
    q = an.load_questionnaire()
    todos = pd.DataFrame({"motivo": ["falhou na atenção", "falhou na atenção", "tempo muito curto", ""]})
    t = an.tabela_descartes(todos, q)
    assert list(t.columns) == ["Motivo", "Respostas descartadas"]
    assert t.values.tolist() == [["Marcou errado a Q18 (pergunta de atenção)", 2], ["Respondeu em menos de 60 s", 1]]


def test_todo_motivo_tem_rotulo_com_inicial_maiuscula():
    rotulos = an.rotulos_motivo(an.load_questionnaire())
    assert set(rotulos) == set(an.MOTIVOS)
    assert all(r[0].isupper() for r in rotulos.values())
