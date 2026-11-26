"""Conteudo da apresentacao: os mesmos slides alimentam a pagina do painel e o HTML estatico (offline)."""
from __future__ import annotations

import html
from datetime import datetime, timezone

import pandas as pd
import plotly.graph_objects as go

import analysis as an
import charts
import ilustracoes
import monitor

INTEGRANTES = ["Bernardo de Resende", "Flávio de Souza", "João Marcelo Carvalho", "Luidi Cadete", "Miguel Figueiredo"]

CONTEXTO = [
    ("Tema", "Estudantes usam assistentes de IA (ChatGPT, Copilot, Claude, Gemini) para aprender a programar."),
    ("Objetivo", "Ver como esse uso se relaciona com a confiança em programar sem IA e com a dependência da ferramenta."),
    ("Como fizemos", "Questionário online e anônimo, com plano registrado antes da coleta, divulgado por WhatsApp."),
    ("Quem participa", "Estudantes de computação ou áreas afins que já usaram IA para estudar programação."),
]

RESUMO_PERGUNTAS = [
    ("Q1–Q2 · Filtro", "É estudante da área? Já usou IA para programar?"),
    ("Q3–Q5 · Perfil", "Período do curso, estágio ou trabalho e há quanto tempo programa."),
    ("Q6–Q9 · Uso da IA", "Com que frequência, quais ferramentas, o que os professores permitem e para quê."),
    ("Q10–Q13 · Confiança", "Consegue resolver, depurar, fazer prova e estudar sem IA?"),
    ("Q14–Q17 · Dependência", "Recorre à IA antes de tentar? Teria dificuldade sem ela? Usa código sem entender?"),
    ("Q18–Q20 · Fechamento", "Pergunta de atenção, efeito da IA no aprendizado e um comentário opcional."),
]

LIMITACOES = [
    "Amostra não probabilística (conveniência e bola de neve): os resultados descrevem quem respondeu e não podem ser generalizados.",
    "Confiança e dependência são percepções autorrelatadas, não medem desempenho real.",
    "Desejabilidade social: estudantes podem subestimar o uso de IA; a política dos professores (Q8) ajuda a interpretar.",
    "Survey observa associações, nunca causas.",
    "Anonimato impede bloquear totalmente respostas repetidas; duplicatas evidentes são descartadas e quase-duplicatas são revisadas.",
    "Amostra pequena e três testes: usamos testes não paramétricos, tamanho de efeito e correção de Holm.",
]


def magnitude(nome: str, valor: float) -> str:
    v = abs(valor)
    if nome.startswith("ε"):
        return "fraco" if v < 0.04 else "moderado" if v < 0.16 else "forte"
    return "desprezível" if v < 0.1 else "pequeno" if v < 0.3 else "médio" if v < 0.5 else "grande"


def _p(p: float) -> str:
    """Devolve ' < 0,001' ou ' = 0,012' (ja com o operador)."""
    return " —" if pd.isna(p) else (" < 0,001" if p < 0.001 else f" = {p:.3f}".replace(".", ","))


def _f(x: float, d: int = 2) -> str:
    return "—" if pd.isna(x) else f"{x:.{d}f}".replace(".", ",")


ROTULOS_ITENS = {
    "Q10": "Q10 · Resolvo sem IA", "Q11": "Q11 · Faria prova sem ajuda", "Q12": "Q12 · Depuro sem IA",
    "Q13": "Q13 · Estudo sem IA", "Q14": "Q14 · Recorro à IA antes de tentar", "Q15": "Q15 · Sem IA teria dificuldade",
    "Q16": "Q16 · Uso código sem entender", "Q17": "Q17 · Tento sozinho antes",
}

TITULOS_CURTOS = {"QP3": "Quem só gera código tem confiança diferente de quem só tira dúvidas?"}


AJUDA_NOTA = ("Como ler a nota: cada estudante responde 4 perguntas de 1 a 5, e a nota é a média delas "
              "(ex.: 4, 4, 3 e 4 = 3,75). Cada ponto é um estudante, a linha dentro da caixa é a nota do meio (mediana) "
              "e, quanto mais alto, mais confiança.")


def explicar(r: pd.Series, rq: dict, q: dict, sc: pd.DataFrame, posthoc: pd.DataFrame | None) -> tuple[list, str]:
    """Blocos (titulo, texto) em linguagem simples e nota tecnica. Nunca afirma causalidade; respeita o p ajustado."""
    if r["n"] < 4 or pd.isna(r["p"]):
        porque = "Ainda não há respostas suficientes para comparar."
        if rq["test"] == "mannwhitney":
            cont = an.grupo_exclusivo(sc[rq["group"]], *rq["groups"]).value_counts()
            gera, duvida = (int(cont.get(g, 0)) for g in rq["groups"])
            porque = (f"Os grupos ficaram muito desiguais: só gera código = {gera}; só tira dúvidas = {duvida}. "
                      "Assim não há como comparar com segurança.")
        return ([("Resposta", "Não deu para responder (resultado inconclusivo)."), ("Por quê", porque)],
                f"Teste não realizado · n no recorte = {int(r['n'])} · indica no máximo associação, não causalidade.")

    sig = r["p_holm"] < 0.05
    blocos = []
    if rq["test"] == "spearman":
        sentido = "menor" if r["efeito"] < 0 else "maior"
        blocos.append(("Resposta", "Sim, encontramos relação." if sig else "Não encontramos relação."))
        blocos.append(("O que vimos", f"Quem usa IA com mais frequência mostrou confiança {sentido}." if sig else
                       "Quem usa IA mais vezes não mostrou confiança claramente diferente de quem usa menos."))
    elif rq["test"] == "kruskal":
        grupos = sc.dropna(subset=[rq["group"], rq["y"]]).groupby(rq["group"])[rq["y"]]
        med, cont = grupos.median(), grupos.size()
        txt = " · ".join(f"{charts.rotulo(q, rq['group'], k)}: {_f(v)} ({cont[k]} pessoas)" for k, v in med.items())
        blocos.append(("Resposta", "Sim, a dependência muda entre os períodos." if sig else "Não encontramos diferença entre os períodos."))
        blocos.append(("Mediana por período (1 a 5)", txt))
        if sig and posthoc is not None and not posthoc.empty:
            pares = posthoc[posthoc["p_holm"] < 0.05]
            if len(pares):
                blocos.append(("Grupos que diferem", "; ".join(f"{a} × {b}" for a, b in zip(pares["grupo_a"], pares["grupo_b"]))))
    else:
        direcao = "mais" if r["efeito"] > 0 else "menos"
        blocos.append(("Resposta", "Sim, os dois grupos diferem." if sig else "Não encontramos diferença entre os dois grupos."))
        if sig:
            blocos.append(("O que vimos", f"Quem só gera código mostrou {direcao} confiança."))
    blocos.append(("Cuidado", "É uma relação observada, não prova que uma coisa causa a outra." if sig else
                   "Isso não prova que não existe: com poucas respostas, uma diferença pequena pode passar despercebida."))
    nota = (f"Detalhes técnicos: {r['teste']} · {r['efeito_nome']} = {_f(r['efeito'])} (efeito {magnitude(r['efeito_nome'], r['efeito'])}) · "
            f"p{_p(r['p'])} · p ajustado (Holm){_p(r['p_holm'])} (relação se menor que 0,05) · n = {int(r['n'])} · "
            f"margem de erro ±{_f(r['margem_de_erro_pp'], 1)} p.p. · associação, não causalidade.")
    if r["n"] < monitor.MINIMO:
        nota += f" Atenção: n abaixo do mínimo planejado ({monitor.MINIMO})."
    return blocos, nota


def build_slides(bruto: pd.DataFrame, q: dict, sintetico: bool = False) -> list[dict]:
    todos = an.classify(bruto, q)
    validos = todos[todos["valida"]]
    sc = an.add_scores(validos, q)
    res = an.answer_rqs(validos, q).set_index("QP")
    n, nt = len(validos), len(todos)
    slides: list[dict] = []

    aviso = "DADOS SINTÉTICOS DE DESENVOLVIMENTO: não representam coleta real." if sintetico else ""
    slides.append({"titulo": q["title"], "texto": f"Medição e Experimentação em Engenharia de Software. {aviso}".strip(), "fig": None,
                   "capa": True, "imagem": ilustracoes.CAPA, "integrantes": INTEGRANTES})
    slides.append({"titulo": "O que é o trabalho", "texto": "", "fig": None, "imagem": ilustracoes.CONTEXTO, "blocos": CONTEXTO})
    slides.append({"titulo": "O que perguntamos", "texto": "20 perguntas. As de confiança e dependência usam uma escala de 1 (discordo totalmente) a 5 (concordo totalmente).",
                   "fig": None, "blocos": RESUMO_PERGUNTAS})

    por_que = an.tabela_descartes(todos, q)
    slides.append({"titulo": "Quem respondeu", "fig": None,
                   "cartoes": [(nt, "respostas recebidas"), (n, "válidas"), (nt - n, "descartadas")],
                   "blocos": [("Por que foram descartadas", "; ".join(f"{m}: {c}" for m, c in por_que.values.tolist()))] if len(por_que) else [],
                   "texto": f"Margem de erro: ±{_f(100 * an.margin_of_error(0.5, n), 1) if n else '—'} p.p."})

    if n:
        a = validos["Q3"].map(lambda v: charts.rotulo(q, "Q3", v)).value_counts()
        b = validos["Q6"].map(lambda v: charts.rotulo(q, "Q6", v)).value_counts()
        slides.append({"titulo": "Perfil da amostra", "texto": "Período do curso e frequência de uso de IA nos estudos.", "altura": 450,
                       "fig": charts.fig_dupla_barras(a, "Período do curso", b, "Frequência de uso")})
        fig = charts.fig_diverging(validos, q, q["constructs"]["confianca"]["items"] + q["constructs"]["dependencia"]["items"])
        if fig is not None:
            charts.legenda_grande(fig, ROTULOS_ITENS)
        slides.append({"titulo": "Confiança e dependência", "fig": fig, "texto": "", "altura": 365,
                       "blocos": [("Como ler", "Cada barra é uma frase do questionário. Vermelho = discordou; azul = concordou."),
                                  ("Q10 a Q13", "Confiança em programar sem IA."),
                                  ("Q14 a Q17", "Dependência da IA. A Q17 é uma frase ao contrário: sua nota é invertida na média.")]})

    for rq in q["research_questions"]:
        if rq["id"] not in res.index:
            continue
        r = res.loc[rq["id"]].copy(); r["QP"] = rq["id"]
        ph = None
        fig = None
        if n:
            if rq["test"] == "kruskal":
                ph = an.dunn(sc[rq["y"]], sc[rq["group"]])
                if not ph.empty:
                    ph["grupo_a"] = ph["grupo_a"].map(lambda v: charts.rotulo(q, rq["group"], v))
                    ph["grupo_b"] = ph["grupo_b"].map(lambda v: charts.rotulo(q, rq["group"], v))
            if rq["test"] == "spearman":
                dd = sc.dropna(subset=[rq["x"], rq["y"]]).assign(frequência=lambda d: d[rq["x"]].map(lambda v: charts.rotulo(q, rq["x"], v)))
                ordem = [o["label"] for o in an.item_map(q)[rq["x"]]["options"]]
                fig = charts.fig_box(dd, "frequência", rq["y"], "Confiança (média de 1 a 5)", ordem, "Frequência de uso de IA")
            else:
                g = rq["group"]
                dd = sc.dropna(subset=[g, rq["y"]])
                ordem = [o["label"] for o in an.item_map(q)[g]["options"]]
                if rq["test"] == "mannwhitney":
                    nomes = {"gerar_codigo": "Só gera código", "duvidas": "Só tira dúvidas"}
                    ordem = [nomes.get(x, x) for x in rq["groups"]]
                    dd = dd.assign(grupo=an.grupo_exclusivo(dd[g], *rq["groups"]).map(nomes)).dropna(subset=["grupo"])
                else:
                    dd = dd.assign(grupo=dd[g].map(lambda v: charts.rotulo(q, g, v)))
                titulo_y = f"{q['constructs'][rq['y']]['label']} (média de 1 a 5)"
                titulo_x = "Período do curso" if rq["test"] == "kruskal" else "Grupo"
                fig = charts.fig_box(dd, "grupo", rq["y"], titulo_y, ordem, titulo_x)
        blocos, nota = explicar(r, rq, q, sc, ph)
        slides.append({"titulo": f"{rq['id'].replace('QP', 'RQ')}: {TITULOS_CURTOS.get(rq['id'], rq['text'])}", "texto": "", "blocos": blocos, "nota": nota, "fig": fig, "lado": True,
                       "altura": 380 if rq["id"] == "QP1" else 460, "ajuda": AJUDA_NOTA if rq["id"] == "QP1" else ""})

    if n:
        alfas = {c["label"]: an.cronbach(validos, q, key)["alpha"] for key, c in q["constructs"].items() if len(c["items"]) > 1}
        leitura = [(f"{nome}: {_f(a)}", "As 4 perguntas combinam bem entre si." if a >= 0.7 else
                    "As 4 perguntas combinam pouco: olhe este resultado com cautela.") for nome, a in alfas.items() if not pd.isna(a)]
        slides.append({"titulo": "Confiabilidade: as perguntas combinam entre si?", "texto": "", "lado": True, "altura": 380,
                       "blocos": [("O que é", "Cada nota é a média de 4 perguntas. O alfa de Cronbach mostra se elas andam juntas, "
                                              "como se medissem a mesma coisa. A partir de 0,70 é aceitável.")] + leitura,
                       "fig": charts.fig_alfa(alfas)})

    slides.append({"titulo": "Limitações", "fig": None, "lista": LIMITACOES, "texto": ""})
    slides.append({"titulo": "Obrigado", "fig": None, "texto": "Código e protocolo estão no repositório do grupo; os dados brutos ficam fora dele, por privacidade.", "capa": True})
    return slides


CSS = """:root{--bg:#f5f0e4;--ink:#1d1b16;--muted:#6a6356;--line:#ddd4c1;--accent:#9a5b00}
@media(prefers-color-scheme:dark){:root{--bg:#16151a;--ink:#ece8df;--muted:#8d8a93;--line:#2b2a31;--accent:#e3b04b}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",sans-serif}
.slide{display:none;min-height:100vh;padding:2vh 6vw 8vh;flex-direction:column;justify-content:center;max-width:1200px;margin:0 auto}.slide.on{display:flex}
h1{font-size:clamp(1.6rem,3.2vw,2.6rem);font-weight:500;line-height:1.2;margin:0 0 .8em}.capa h1{font-size:clamp(2rem,5vw,3.6rem)}
p,li{font-size:clamp(1rem,1.7vw,1.35rem);line-height:1.55;color:var(--muted);max-width:60em}li{margin:.5em 0}.fig{margin:1em 0;width:100%;overflow:hidden}.slide>*{min-width:0;max-width:100%}.js-plotly-plot,.plotly-graph-div{width:100%!important}
nav{position:fixed;left:0;right:0;bottom:0;display:flex;justify-content:space-between;align-items:center;padding:.8rem 1.4rem;background:var(--bg);border-top:1px solid var(--line);color:var(--muted);font-size:.95rem}
button{font:inherit;color:var(--ink);background:transparent;border:1px solid var(--muted);border-radius:8px;padding:.4rem 1rem;cursor:pointer}
.bar{position:fixed;top:0;left:0;height:3px;background:var(--accent);width:0}
.cartoes{display:flex;gap:1.2rem;flex-wrap:wrap;margin:.5em 0 1em}.cartao{flex:1;min-width:11rem;border:1px solid var(--line);border-radius:14px;padding:1.2rem;text-align:center}
.cartao b{display:block;font-size:clamp(3rem,7vw,5.5rem);line-height:1.1}.cartao span{font-size:1.4rem;color:var(--muted)}
h2{font-size:1.15rem;margin:.8em 0 .1em;color:var(--accent)}.imagem{max-width:46rem;width:100%;margin:.5em auto}.slide .integrantes{font-size:1.35rem;color:var(--ink)}
.blocos{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:0 1.8rem}.bloco p{margin:0;color:var(--ink)}.slide .nota{font-size:.95rem;margin-top:1.2em}"""

JS = """const S=[...document.querySelectorAll('.slide')];let i=0;
function go(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,k)=>s.classList.toggle('on',k===i));
document.getElementById('c').textContent=(i+1)+' / '+S.length;document.querySelector('.bar').style.width=((i+1)/S.length*100)+'%';
window.dispatchEvent(new Event('resize'))}
document.addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();go(i+1)}
if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();go(i-1)}if(e.key==='Home')go(0);if(e.key==='End')go(S.length-1)});
document.getElementById('prev').onclick=()=>go(i-1);document.getElementById('next').onclick=()=>go(i+1);go(0);"""


def build_html(slides: list[dict], sintetico: bool = False) -> str:
    """HTML autonomo (Plotly embutido) que abre offline. Setas, espaco e botoes navegam."""
    secoes, primeiro = [], True
    for s in slides:
        corpo = f"<h1>{html.escape(s['titulo'])}</h1>"
        if s.get("integrantes"):
            corpo += f'<p class="integrantes">{html.escape(" · ".join(s["integrantes"]))}</p>'
        if s.get("imagem"):
            corpo += f'<div class="imagem">{s["imagem"]}</div>' 
        if s.get("cartoes"):
            corpo += '<div class="cartoes">' + "".join(
                f'<div class="cartao"><b>{v}</b><span>{html.escape(t)}</span></div>' for v, t in s["cartoes"]) + "</div>"
        if s.get("texto"):
            corpo += f"<p>{html.escape(s['texto'])}</p>"
        if s.get("blocos"):
            corpo += '<div class="blocos">' + "".join(
                f'<div class="bloco"><h2>{html.escape(t)}</h2><p>{html.escape(x)}</p></div>' for t, x in s["blocos"]) + "</div>"
        if s.get("lista"):
            corpo += "<ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in s["lista"]) + "</ul>"
        if s.get("ajuda"):
            corpo += f'<p>{html.escape(s["ajuda"])}</p>'
        if s.get("fig") is not None:
            fig: go.Figure = s["fig"]
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(size=15))
            corpo += '<div class="fig">' + fig.to_html(full_html=False, include_plotlyjs="inline" if primeiro else False,
                                                      config={"displayModeBar": False}) + "</div>"
            primeiro = False
        if s.get("nota"):
            corpo += f'<p class="nota">{html.escape(s["nota"])}</p>'
        secoes.append(f'<section class="slide{" capa" if s.get("capa") else ""}">{corpo}</section>')
    gerado = datetime.now(timezone.utc).strftime("%d/%m/%Y %H:%M UTC")
    aviso = " · DADOS SINTÉTICOS" if sintetico else ""
    return (f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>Apresentação do survey</title><style>{CSS}</style><body><div class=\"bar\"></div>{''.join(secoes)}"
            f'<nav><span>Gerado em {gerado}{aviso}</span><span><button id="prev">←</button> <span id="c"></span> <button id="next">→</button></span></nav>'
            f"<script>{JS}</script></body></html>")
