"""Desenhos SVG proprios dos slides de abertura: sem arquivos externos, funcionam offline e em tema claro ou escuro."""
from __future__ import annotations

_AZUL, _LARANJA, _CINZA, _FUNDO = "#3b82c4", "#e08a00", "#8a8f98", "#2b3140"
_FONTE = "font-family='system-ui, sans-serif' text-anchor='middle'"


def _svg(largura: int, altura: int, corpo: str) -> str:
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {largura} {altura}' width='100%'>{corpo}</svg>"


# notebook com codigo e um assistente de IA conversando
CAPA = _svg(720, 230, f"""
<rect x='120' y='20' width='290' height='170' rx='12' fill='{_FUNDO}' stroke='{_CINZA}' stroke-width='4'/>
<rect x='145' y='48' width='90' height='10' rx='5' fill='{_AZUL}'/><rect x='245' y='48' width='60' height='10' rx='5' fill='{_CINZA}'/>
<rect x='165' y='72' width='150' height='10' rx='5' fill='{_LARANJA}'/><rect x='165' y='96' width='110' height='10' rx='5' fill='{_CINZA}'/>
<rect x='185' y='120' width='170' height='10' rx='5' fill='{_AZUL}'/><rect x='165' y='144' width='70' height='10' rx='5' fill='{_LARANJA}'/>
<rect x='145' y='168' width='40' height='10' rx='5' fill='{_CINZA}'/>
<path d='M90 196 H440 L420 215 H110 Z' fill='{_CINZA}'/>
<rect x='470' y='45' width='140' height='110' rx='26' fill='{_AZUL}'/>
<line x1='540' y1='45' x2='540' y2='22' stroke='{_AZUL}' stroke-width='6'/><circle cx='540' cy='18' r='9' fill='{_LARANJA}'/>
<circle cx='510' cy='90' r='13' fill='#fff'/><circle cx='570' cy='90' r='13' fill='#fff'/>
<rect x='505' y='122' width='70' height='9' rx='4' fill='#fff'/>
<path d='M470 125 L430 140 L470 145 Z' fill='{_AZUL}'/>
<text x='540' y='195' {_FONTE} font-size='24' font-weight='700' fill='{_AZUL}'>IA</text>""")

# estudante, assistente de IA e as duas coisas medidas
CONTEXTO = _svg(720, 200, f"""
<circle cx='100' cy='55' r='28' fill='{_CINZA}'/><path d='M50 140 Q50 90 100 90 Q150 90 150 140 Z' fill='{_CINZA}'/>
<text x='100' y='175' {_FONTE} font-size='20' fill='{_CINZA}'>Estudante</text>
<path d='M175 90 H275 M265 78 L280 90 L265 102' stroke='{_LARANJA}' stroke-width='7' fill='none'/>
<text x='227' y='65' {_FONTE} font-size='18' fill='{_LARANJA}'>usa</text>
<rect x='300' y='40' width='110' height='95' rx='22' fill='{_AZUL}'/>
<circle cx='333' cy='78' r='11' fill='#fff'/><circle cx='377' cy='78' r='11' fill='#fff'/><rect x='327' y='104' width='56' height='8' rx='4' fill='#fff'/>
<text x='355' y='175' {_FONTE} font-size='20' fill='{_AZUL}'>Assistente de IA</text>
<path d='M435 90 H500 M490 78 L505 90 L490 102' stroke='{_LARANJA}' stroke-width='7' fill='none'/>
<rect x='525' y='25' width='185' height='55' rx='12' fill='none' stroke='{_AZUL}' stroke-width='4'/>
<text x='617' y='60' {_FONTE} font-size='22' font-weight='700' fill='{_AZUL}'>Confiança?</text>
<rect x='525' y='105' width='185' height='55' rx='12' fill='none' stroke='{_LARANJA}' stroke-width='4'/>
<text x='617' y='140' {_FONTE} font-size='22' font-weight='700' fill='{_LARANJA}'>Dependência?</text>""")
