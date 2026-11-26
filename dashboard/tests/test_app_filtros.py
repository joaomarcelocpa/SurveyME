"""Filtros sem textos em ingles."""
import sys
from pathlib import Path

import streamlit as st
from streamlit.testing.v1 import AppTest

DASH = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DASH))

import seed_dev  # noqa: E402
from analysis import rows_to_df  # noqa: E402


def test_filtros_em_portugues(monkeypatch, tmp_path):
    csv = tmp_path / "dados.csv"
    rows_to_df(seed_dev.gerar(80)).to_csv(csv, index=False)
    monkeypatch.setenv("SURVEY_SOURCE", f"csv:{csv}")
    st.cache_data.clear()

    at = AppTest.from_file(str(DASH / "app.py"), default_timeout=120).run()

    assert not at.exception
    assert len(at.sidebar.multiselect) == 7
    for filtro in at.sidebar.multiselect:
        assert filtro.proto.placeholder == "Escolha as opções"
