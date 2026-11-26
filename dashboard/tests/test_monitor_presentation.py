import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import analysis as an  # noqa: E402
import monitor  # noqa: E402
import presentation  # noqa: E402
import seed_dev  # noqa: E402

Q = an.load_questionnaire()


def dados():
    bruto = an.rows_to_df(seed_dev.gerar(80))
    return bruto, an.classify(bruto, Q)


def test_acumulado_e_monotonico_e_termina_no_total():
    _, todos = dados()
    ac = monitor.acumulado(todos)
    assert ac["recebidas"].is_monotonic_increasing and ac["válidas"].is_monotonic_increasing
    assert ac["recebidas"].iloc[-1] == len(todos) and ac["válidas"].iloc[-1] == todos["valida"].sum()


def test_rajadas_detecta_cinco_em_cinco_minutos():
    t0 = pd.Timestamp("2026-11-13 12:00", tz="UTC")
    rapido = pd.DataFrame({"created_at": [t0 + pd.Timedelta(seconds=30 * i) for i in range(6)]})
    lento = pd.DataFrame({"created_at": [t0 + pd.Timedelta(minutes=30 * i) for i in range(6)]})
    assert len(monitor.rajadas(rapido)) == 1 and monitor.rajadas(rapido).iloc[0]["respostas"] == 6
    assert monitor.rajadas(lento).empty


def test_cobertura_cobre_as_tres_qps():
    _, todos = dados()
    cob = monitor.cobertura(todos[todos.valida], Q)
    assert set(cob["QP"]) == {"QP1", "QP2", "QP3"}
    assert set(cob["situação"]) <= {"ok", "baixa"}


def test_apresentacao_slides_e_texto_sem_causalidade():
    bruto, _ = dados()
    slides = presentation.build_slides(bruto, Q, True)
    assert slides[0]["capa"] and slides[-1]["titulo"] == "Obrigado"
    qps = [s for s in slides if s["titulo"].startswith("RQ")]
    assert len(qps) == 3 and all("não causalidade" in s["nota"] for s in qps)
    assert "DADOS SINTÉTICOS" in slides[0]["texto"]


def test_html_estatico_funciona_offline():
    bruto, _ = dados()
    h = presentation.build_html(presentation.build_slides(bruto, Q, True), True)
    import re
    # nenhum recurso externo e carregado: plotly vai embutido (as URLs que aparecem estao dentro do codigo dele)
    assert not re.search(r"<(script|link|img|iframe)[^>]+(src|href)=[\"']https?:", h)
    assert h.count('class="slide') >= 9 and "DADOS SINTÉTICOS" in h


def test_magnitude_de_efeito():
    assert presentation.magnitude("ρ", -0.73) == "grande"
    assert presentation.magnitude("ε²", 0.02) == "fraco"
    assert presentation.magnitude("r (bisserial por postos)", 0.05) == "desprezível"


def test_sem_url_do_banco_a_mensagem_diz_o_que_fazer(monkeypatch):
    import pytest
    from data_source import ConfigError, load_raw
    monkeypatch.delenv("DATABASE_URL_RO", raising=False)
    monkeypatch.delenv("SURVEY_SOURCE", raising=False)
    with pytest.raises(ConfigError, match="dashboard/.env"):
        load_raw()


def test_slides_legiveis_para_projecao():
    bruto, _ = dados()
    slides = {s["titulo"]: s for s in presentation.build_slides(bruto, Q, True)}
    quem = slides["Quem respondeu"]
    assert quem["fig"] is None and [t for _, t in quem["cartoes"]] == ["respostas recebidas", "válidas", "descartadas"]
    for titulo, s in slides.items():
        if titulo.startswith("RQ"):
            assert s["blocos"][0][0] == "Resposta"
            assert s["fig"].layout.xaxis.title.text[0].isupper()
    assert any(t.startswith("RQ3: Quem só gera código") for t in slides)
    assert "Q10 · Resolvo sem IA" in slides["Confiança e dependência"]["fig"].layout.yaxis.ticktext


def test_slides_de_abertura():
    bruto, _ = dados()
    slides = presentation.build_slides(bruto, Q, True)
    capa, contexto, perguntas = slides[:3]
    assert len(capa["integrantes"]) == 5 and capa["imagem"].startswith("<svg")
    assert contexto["titulo"] == "O que é o trabalho" and contexto["imagem"].startswith("<svg")
    assert perguntas["titulo"] == "O que perguntamos" and len(perguntas["blocos"]) == 6
    assert slides[3]["titulo"] == "Quem respondeu"
    h = presentation.build_html(slides, True)
    assert "Miguel Figueiredo" in h and h.count("<svg xmlns") >= 2


def test_so_a_rq1_explica_como_ler_a_nota():
    bruto, _ = dados()
    slides = presentation.build_slides(bruto, Q, True)
    com_ajuda = [s["titulo"][:3] for s in slides if s.get("ajuda")]
    assert com_ajuda == ["RQ1"]
    assert "3,75" in next(s["ajuda"] for s in slides if s.get("ajuda"))
    assert "Como ler a nota" in presentation.build_html(slides, True)
