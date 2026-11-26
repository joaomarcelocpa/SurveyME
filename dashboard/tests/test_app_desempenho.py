"""Trocar de slide nao pode recalcular a apresentacao."""
import sys
from pathlib import Path

import streamlit as st
from streamlit.testing.v1 import AppTest

DASH = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DASH))

import presentation  # noqa: E402
import seed_dev  # noqa: E402
from analysis import rows_to_df  # noqa: E402


def test_trocar_de_slide_nao_recalcula(monkeypatch, tmp_path):
    csv = tmp_path / "dados.csv"
    rows_to_df(seed_dev.gerar(80)).to_csv(csv, index=False)
    monkeypatch.setenv("SURVEY_SOURCE", f"csv:{csv}")
    chamadas = []
    original = presentation.build_slides
    monkeypatch.setattr(presentation, "build_slides", lambda *a, **k: chamadas.append(1) or original(*a, **k))
    st.cache_data.clear()
    st.cache_resource.clear()

    at = AppTest.from_file(str(DASH / "app.py"), default_timeout=120).run()
    at.sidebar.radio[0].set_value("Apresentação").run()
    for _ in range(3):
        next(b for b in at.button if "Próximo" in b.label).click().run()
    next(b for b in at.button if "Anterior" in b.label).click().run()

    assert not at.exception
    assert at.session_state["slide"] == 2
    assert len(chamadas) == 1
