# Assistentes de IA no Aprendizado de Programação: Confiança e Dependência Percebidas por Estudantes de Computação

**Relatório final do survey** · Medição e Experimentação em Engenharia de Software · 2º/2026

Bernardo de Resende, Flávio de Souza, João Marcelo Carvalho, Luidi Cadete e Miguel Figueiredo
Repositório: <https://github.com/joaomarcelocpa/SurveyME>

> Todos os números abaixo vêm dos dados brutos do banco, lidos pelo mesmo código do painel (`dashboard/analysis.py`), em 25/11/2026. Os dados brutos não estão no repositório; a exportação bruta (CSV) é gerada pelo painel.

---

## 1. Resumo

Foi aplicado um survey anônimo a estudantes de graduação em computação ou áreas afins que já usaram IA para estudar programação. Foram **46 respostas recebidas**, **44 válidas** e 2 descartadas (falha na pergunta de atenção). A amostra ficou **abaixo do mínimo de 50 válidas** fixado no protocolo.

Resultados principais (α = 0,05, p ajustado por Holm):

- **QP1:** não há associação detectável entre frequência de uso e confiança (ρ = −0,06; p = 0,690; p ajustado = 1,000).
- **QP2:** não há diferença detectável na dependência entre períodos (H = 2,89; ε² = 0,067; p = 0,236; p ajustado = 0,708). O grupo do 9º período em diante tem só 2 pessoas.
- **QP3:** **não pôde ser testada**: apenas 1 pessoa usou IA para gerar código sem tirar dúvidas, contra 11 no grupo oposto.

Ausência de significância com n = 44 **não é evidência de ausência de associação**: a amostra tem pouco poder e a margem de erro de pior caso é de ±14,8 p.p.

## 2. Objetivo e questões de pesquisa

**Objetivo (GQM).** *Analisar* o uso de assistentes de IA generativa nos estudos de programação, *com o propósito de* caracterizar e investigar associações, *com respeito à* confiança percebida em programar sem IA e à dependência percebida da ferramenta, *do ponto de vista de* estudantes de graduação, *no contexto de* cursos de computação e áreas afins de instituições brasileiras, no 2º semestre de 2026.

- **QP1.** A frequência de uso de IA se associa à confiança em programar sem IA?
- **QP2.** A dependência percebida varia entre estudantes de períodos diferentes do curso (início, meio, fim)?
- **QP3.** Quem usa IA para gerar código (sem tirar dúvidas) difere, na confiança, de quem a usa para tirar dúvidas (sem gerar código)?

## 3. Método

### 3.1 População e amostragem
Amostragem **não probabilística**, por conveniência e bola de neve, divulgada por WhatsApp (grupos de turmas, cursos e comunidades de programação). Meta de 60 respostas, mínimo de 50 válidas. Margem de erro (95%, p = 0,5): e = 1,96·√(p(1−p)/n), ≈ ±13,9 p.p. com n = 50. Por ser amostra não probabilística, a margem é indicativa e não autoriza generalização.

### 3.2 Instrumento e rastreabilidade
Formulário web próprio (uma pergunta por tela), 20 itens, Likert de 5 pontos (1 = Discordo totalmente, 3 = Depende, 5 = Concordo totalmente). Itens de confiança e dependência são apresentados de forma alternada. Fonte única do instrumento: `questionnaire.json`.

| Item | Conteúdo | Escala | Liga-se a |
|---|---|---|---|
| Q1, Q2 | Estudante da área; já usou IA para programar | Nominal | Filtro de elegibilidade |
| Q3 | Período (1º–4º / 5º–8º / 9º+) | Ordinal | QP2 |
| Q4, Q5 | Estágio/trabalho; tempo de programação | Nominal / Ordinal | Filtros |
| Q6 | Frequência de uso de IA | Ordinal | QP1 |
| Q7 | Ferramentas usadas | Nominal (múltipla) | Descritivo |
| Q8 | Política dos professores | Nominal | Descritivo |
| Q9 | Usos da IA | Nominal (múltipla) | QP3 |
| Q10–Q13 | **Confiança** em programar sem IA | Ordinal (Likert) | QP1, QP3 |
| Q14–Q17 | **Dependência** (Q17 invertido) | Ordinal (Likert) | QP2 |
| Q18 | Pergunta de atenção (“Marque *Discordo totalmente*”) | Nominal | Descarte |
| Q19 | Efeito percebido no aprendizado | Ordinal | Descritivo |
| Q20 | Como a IA mudou sua forma de aprender (aberta) | Texto | Complemento |

Escores: confiança = média de Q10–Q13; dependência = média de Q14–Q17 com Q17 → 6 − x.

### 3.3 Pré-teste
Três estudantes de engenharia de software do 6º período (10/11/2026), cerca de 5 minutos de resposta. Mudanças: remoção da pergunta sobre tipo de instituição (não respondia a nenhuma QP e aumentava o risco de reidentificação) e inclusão de Q8 (política dos professores, para interpretar desejabilidade social). Esses dados não entram na amostra.

### 3.4 Critérios de descarte
Calculados na análise (nenhuma resposta é apagada): fora da população (sem consentimento ou reprovada nos filtros), incompleta, falhou na atenção (Q18 ≠ 1), tempo < 60 s, duplicada (conteúdo idêntico em até 10 min). Quase-duplicatas são só sinalizadas.

### 3.5 Análise estatística
Escalas ordinais → testes não paramétricos. QP1: Spearman (ρ; IC 95% por bootstrap). QP2: Kruskal-Wallis (ε²) com post hoc de Dunn. QP3: Mann-Whitney (r bisserial por postos), comparando grupos exclusivos de Q9. Correção de Holm sobre as três QPs e sobre os post hoc. Confiabilidade: α de Cronbach (aceitável ≥ 0,70). Conclusões descrevem associações, nunca causalidade.

### 3.6 Ética e LGPD
Termo de consentimento antes do questionário; nenhum dado pessoal direto; IP e *user-agent* não são gravados; perfil em faixas; tabela imutável (UPDATE/DELETE/TRUNCATE bloqueados); painel com usuário somente leitura; dados brutos fora do GitHub e mantidos até 31/12/2026.

## 4. Coleta e perfil da amostra

| | n |
|---|---|
| Recebidas | 46 |
| Válidas | 44 |
| Descartadas | 2 |

**Motivo dos descartes:** 2 por falha na pergunta de atenção (Q18 marcado como 5 e como 3). Nenhuma por tempo (mínimo observado: 70 s; mediana: 160 s ≈ 2,7 min), incompletude, população ou duplicidade. Nenhuma quase-duplicata sinalizada.

**Período real:** primeira resposta em 16/11/2026 (18:52), última em 25/11/2026 (17:19). Respostas por dia: 16/11 (2), 18/11 (16), 19/11 (16), 23/11 (8), 25/11 (4). O monitoramento acusou 3 rajadas de 5+ respostas em 5 minutos (18/11 e 19/11), compatíveis com compartilhamento em grupos; não foram descartadas.

**Perfil das 44 respostas válidas:**

| Variável | Distribuição |
|---|---|
| Período (Q3) | 1º–4º: 22 (50%) · 5º–8º: 20 (45%) · 9º+: 2 (5%) |
| Estágio/trabalho (Q4) | Sim 27 (61%) · Não 17 (39%) |
| Tempo programando (Q5) | 3–5 anos: 18 · 1–2: 11 · < 1: 9 · > 5: 6 |
| Frequência de uso (Q6) | Diária 23 · Quase diária 13 · Semanal 4 · Mensal 3 · Raramente 1 |
| Política dos professores (Q8) | Com restrições 21 · Varia 15 · Incentivam 6 · Não permitem 2 |
| Ferramentas (Q7, múltipla) | Claude 35 · ChatGPT 34 · Gemini 24 · Copilot 9 · Outra 11 |
| Usos (Q9, múltipla) | Dúvidas 40 · Corrigir erros 40 · Gerar código 30 · Gerar testes 26 · Outro 11 |
| Efeito percebido (Q19) | Ajudou muito 26 · Ajudou pouco 8 · Atrapalhou pouco 8 · Atrapalhou muito 1 · Indiferente 1 |

A amostra é de uso intenso (82% usam IA diariamente ou quase) e concentrada até o 8º período.

## 5. Resultados

### 5.1 Itens Likert (contagens 1→5)

| Item | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Q10 | 3 | 7 | 12 | 15 | 7 |
| Q11 | 6 | 6 | 12 | 11 | 9 |
| Q12 | 3 | 5 | 10 | 16 | 10 |
| Q13 | 4 | 5 | 11 | 17 | 7 |
| Q14 | 4 | 9 | 18 | 10 | 3 |
| Q15 | 4 | 6 | 12 | 9 | 13 |
| Q16 | 8 | 10 | 15 | 6 | 5 |
| Q17 (como respondido) | 4 | 4 | 15 | 15 | 6 |

Escore de **confiança**: mediana 3,50 (IQR 2,75–4,00; média 3,40). Escore de **dependência**: mediana 3,00 (IQR 2,50–3,31; média 2,97). O gráfico de barras divergentes está na aba “Itens Likert” do painel.

### 5.2 Confiabilidade

| Construto | Itens | n | α | IC 95% | ≥ 0,70? |
|---|---|---|---|---|---|
| Confiança | Q10–Q13 | 44 | **0,811** | [0,70; 0,89] | Sim |
| Dependência | Q14–Q17 | 44 | **0,598** | [0,36; 0,76] | **Não** |

Remover qualquer item da dependência *reduz* o α (sem Q14: 0,52; sem Q15: 0,65; sem Q16: 0,56; sem Q17: 0,36), logo não há item a retirar para melhorar a consistência. Resultados de QP2 devem ser lidos com cautela: o construto é pouco consistente nesta amostra.

### 5.3 Questões de pesquisa

| QP | Teste | n | p bruto | p Holm | Efeito | Margem de erro (p = 0,5) |
|---|---|---|---|---|---|---|
| QP1 | Spearman | 44 | 0,690 | 1,000 | ρ = −0,06 (IC95% −0,39 a 0,27) | ±14,8 p.p. |
| QP2 | Kruskal-Wallis | 44 | 0,236 | 0,708 | ε² = 0,067 (moderado) | ±14,8 p.p. |
| QP3 | Mann-Whitney | 12 | não calculado | — | — | ±28,3 p.p. |

**QP1.** Medianas de confiança por frequência: diária 3,50; quase diária 3,50; semanal 3,63; mensal 4,25 (n = 3); raramente 2,00 (n = 1). Não há associação detectável; o IC de ρ vai de moderadamente negativo a moderadamente positivo, de modo que a amostra não exclui efeitos de tamanho médio.

**QP2.** Medianas de dependência: 1º–4º 2,88 (n = 22); 5º–8º 3,00 (n = 20); 9º+ 2,13 (n = 2). Dunn com Holm: 1º–4º × 5º–8º p = 0,604; 1º–4º × 9º+ p = 0,277; 5º–8º × 9º+ p = 0,272. Nenhum par significativo. O grupo de 9º+ (n = 2) é pequeno demais para qualquer leitura.

**QP3.** Em Q9, 32 pessoas marcaram ambos os usos ou nenhum dos dois e ficam fora do recorte; restaram 1 (só gerar código) e 11 (só dúvidas). Com n = 1 o teste não tem sentido, e o painel exibe “—”. **A QP3 permanece sem resposta.** Marcar múltiplos usos é o padrão: 30 de 44 geram código, mas quase todos também tiram dúvidas.

### 5.4 Respostas abertas (Q20)
21 das 44 respostas válidas têm texto. Leitura preliminar (**ainda sem a codificação independente por dois integrantes prevista no protocolo**): predominam relatos de ganho de rapidez e de apoio à compreensão (“acelerou”, “facilitou”, “explica melhor”), e cinco respostas mencionam, ao lado do benefício, dependência ou perda de base (“fico dependente”, “me perco e fico sem saber o que ela fez”, “serviu como muleta”). Isso é coerente com 59% marcando “ajudou muito” em Q19, mas é impressão do leitor, não resultado codificado.

## 6. Desvios em relação ao protocolo

| # | Desvio | Motivo / efeito |
|---|---|---|
| 1 | Início da coleta em **16/11**, não 13/11 | Abertura do formulário depois do previsto. Reduz a janela, sem outro efeito conhecido. |
| 2 | Coleta estendida: 4 respostas em **25/11**, após o fim previsto (23/11) | Tentativa de alcançar o mínimo de 50. As 4 estão no conjunto analisado. |
| 3 | **44 válidas**, abaixo do mínimo de 50 | Margem de erro de ±14,8 p.p. em vez de ±13,9. Resultados mais frágeis. |
| 4 | **QP3 não testada** | Grupo exclusivo “só gerar código” com n = 1. Resultado reportado como inconclusivo. |
| 5 | **α da dependência = 0,598** (< 0,70) | Protocolo previa reportar análise com/sem item; nenhuma retirada melhora o α, então o construto é mantido com a ressalva. |
| 6 | Codificação de Q20 **incompleta** | Só leitura preliminar; a dupla codificação independente ainda não foi feita. |
| 7 | Mensagem de divulgação diferente da padrão (“alguns segundos”, “precisamos de 50 respostas”) | Redação informal; o tempo real mediano foi 2,7 min. Sem efeito conhecido nos dados. |

Nenhuma mudança foi feita no instrumento, nos critérios de descarte ou nos testes depois do início da coleta (todas as 46 respostas são da versão 1.0.0 do formulário). O protocolo foi entregue e versionado antes da primeira resposta (últimas alterações do protocolo em 12/11/2026; primeira resposta em 16/11/2026).

## 7. Ameaças à validade

- **Autosseleção e viés de canal:** quem respondeu tende a ser usuário frequente de IA (82% diário ou quase) e vem de grupos de WhatsApp; não generalizar.
- **Desejabilidade social:** possível subestimação do uso; 48% relatam restrições dos professores (Q8).
- **Autorrelato:** confiança e dependência são percepções, não desempenho.
- **Validade de construto:** dependência com α = 0,598.
- **Validade de conclusão:** n = 44, três testes, grupos desbalanceados (9º+ com 2; “só gerar código” com 1). Falta de significância ≠ ausência de efeito.
- **Respostas repetidas:** anonimato impede bloqueio total; mitigado por marcador no aparelho, descarte de idênticas e sinalização de quase-duplicatas (nenhuma encontrada).
- **Causalidade:** apenas associações.

## 8. Conclusões e trabalho futuro

Com 44 respostas válidas, não encontramos associação entre frequência de uso e confiança (QP1) nem diferença de dependência entre períodos (QP2), e a QP3 ficou sem resposta por desbalanceamento. A amostra é pequena, concentrada em usuários frequentes e com um construto (dependência) pouco consistente; os resultados são **exploratórios**. Em um novo ciclo: ampliar e diversificar a amostra (especialmente 9º período em diante), formular Q9 como escolha do uso *principal* para viabilizar a QP3, e revisar os itens de dependência.

## 9. Evidências da coleta

- Exportação bruta (CSV) com data e hora de cada resposta, gerada na aba “Exportação” do painel, sem dados pessoais.
- Capturas datadas dos canais de divulgação, com nomes de terceiros ocultados.
- Acesso ao painel e ao banco durante a apresentação (página “Evidências” do painel).
- Histórico de commits do repositório comprovando a entrega do protocolo antes da coleta.

**Divulgação.** Em 18/11/2026, às 19:07, um integrante publicou o convite em um grupo de estudantes de Engenharia de Software; em 19/11/2026, às 11:19, outro integrante repassou o link a um grupo de contatos, e uma pessoa respondeu às 11:50 que pediu a seus alunos que respondessem. Esses horários coincidem com as rajadas apontadas pelo monitoramento (18/11 a partir de 19:09 e 19/11 a partir de 11:50), o que as explica como compartilhamento em grupo, e não como automação.

![Divulgação em grupo de WhatsApp, 18/11/2026, 19:07.](evidencias/divulgacao-18-11.jpg){width=45%}

![Divulgação por mensagem repassada, 19/11/2026, 11:19.](evidencias/divulgacao-19-11.jpg)

**Observação sobre a mensagem.** O texto usado em 18/11 diz que o formulário leva “apenas alguns segundos” e que o grupo precisa de “pelo menos 50 respostas”, enquanto o protocolo previa uma mensagem padrão com tempo de cerca de 5 minutos. O tempo real mediano foi de 2,7 min. É um desvio menor na redação da divulgação (item 7 dos desvios).
