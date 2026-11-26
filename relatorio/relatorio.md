# Assistentes de IA no Aprendizado de Programação: Confiança e Dependência Percebidas por Estudantes de Computação

**Relatório final do survey** · Medição e Experimentação em Engenharia de Software · 2º/2026

Bernardo de Resende, Flávio de Souza, João Marcelo Carvalho, Luidi Cadete e Miguel Figueiredo
Repositório: <https://github.com/joaomarcelocpa/SurveyME>

> Todos os números abaixo vêm dos dados brutos do banco, lidos pelo mesmo código do painel (`dashboard/analysis.py`), em 26/11/2026. Os dados brutos não estão no repositório; a exportação bruta (CSV) é gerada pelo painel.

---

## 1. Resumo

Foi aplicado um survey anônimo a estudantes de graduação em computação ou áreas afins que já usaram IA para estudar programação. Foram **52 respostas recebidas**, **50 válidas** e 2 descartadas (falha na pergunta de atenção). A amostra atingiu **exatamente o mínimo de 50 válidas** fixado no protocolo, mas só com respostas recebidas depois do fim previsto da coleta.

Resultados principais (α = 0,05, p ajustado por Holm):

- **QP1:** não há associação detectável entre frequência de uso e confiança (ρ = −0,12; p = 0,390; p ajustado = 1,000).
- **QP2:** não há diferença detectável na dependência entre períodos (H = 0,80; ε² = 0,016; p = 0,670; p ajustado = 1,000). O grupo do 9º período em diante tem só 3 pessoas.
- **QP3:** **não pôde ser testada**: apenas 1 pessoa usou IA para gerar código sem tirar dúvidas, contra 12 no grupo oposto.

Ausência de significância com n = 50 **não é evidência de ausência de associação**: a amostra tem pouco poder e a margem de erro de pior caso é de ±13,9 p.p.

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
| Recebidas | 52 |
| Válidas | 50 |
| Descartadas | 2 |

**Motivo dos descartes:** 2 por falha na pergunta de atenção (Q18 marcado como 5 e como 3). Nenhuma por tempo (mínimo observado: 65 s; mediana: 146 s ≈ 2,4 min), incompletude, população ou duplicidade. Nenhuma quase-duplicata sinalizada.

**Período real:** primeira resposta em 16/11/2026 (18:52), última em 26/11/2026 (11:28). Respostas por dia: 16/11 (2), 18/11 (16), 19/11 (16), 23/11 (8), 25/11 (7), 26/11 (3). O monitoramento acusou 3 rajadas de 5+ respostas em 5 minutos (18/11 e 19/11), compatíveis com compartilhamento em grupos; não foram descartadas.

![Respostas recebidas por dia (horário de Brasília). A linha tracejada marca o fim previsto da coleta.](figuras/por_dia.pdf)

**Perfil das 50 respostas válidas:**

| Variável | Distribuição |
|---|---|
| Período (Q3) | 1º–4º: 25 (50%) · 5º–8º: 22 (44%) · 9º+: 3 (6%) |
| Estágio/trabalho (Q4) | Sim 31 (62%) · Não 19 (38%) |
| Tempo programando (Q5) | 3–5 anos: 21 · 1–2: 13 · < 1: 10 · > 5: 6 |
| Frequência de uso (Q6) | Diária 26 · Quase diária 14 · Semanal 5 · Mensal 4 · Raramente 1 |
| Política dos professores (Q8) | Com restrições 25 · Varia 16 · Incentivam 6 · Não permitem 3 |
| Ferramentas (Q7, múltipla) | Claude 40 · ChatGPT 38 · Gemini 24 · Outra 12 · Copilot 11 |
| Usos (Q9, múltipla) | Dúvidas 46 · Corrigir erros 46 · Gerar código 35 · Gerar testes 29 · Outro 11 |
| Efeito percebido (Q19) | Ajudou muito 28 · Ajudou pouco 11 · Atrapalhou pouco 8 · Atrapalhou muito 2 · Indiferente 1 |

A amostra é de uso intenso (80% usam IA diariamente ou quase) e concentrada até o 8º período.

## 5. Resultados

### 5.1 Itens Likert (contagens 1→5)

| Item | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Q10 | 4 | 7 | 14 | 17 | 8 |
| Q11 | 7 | 6 | 14 | 14 | 9 |
| Q12 | 4 | 7 | 11 | 18 | 10 |
| Q13 | 6 | 5 | 11 | 20 | 8 |
| Q14 | 5 | 9 | 19 | 11 | 6 |
| Q15 | 5 | 7 | 13 | 10 | 15 |
| Q16 | 8 | 12 | 16 | 8 | 6 |
| Q17 (como respondido) | 5 | 6 | 16 | 16 | 7 |

Escore de **confiança**: mediana 3,50 (IQR 2,75–4,00; média 3,36). Escore de **dependência**: mediana 3,00 (IQR 2,50–3,50; média 3,02). As barras divergentes estão abaixo e também na aba “Itens Likert” do painel.

![Itens Likert de confiança e dependência (50 respostas válidas), em barras divergentes.](figuras/likert.pdf)


### 5.2 Confiabilidade

| Construto | Itens | n | α | IC 95% | ≥ 0,70? |
|---|---|---|---|---|---|
| Confiança | Q10–Q13 | 50 | **0,808** | [0,70; 0,88] | Sim |
| Dependência | Q14–Q17 | 50 | **0,588** | [0,36; 0,75] | **Não** |

Retirar um item muda pouco o α (sem Q14: 0,49; sem Q15: 0,60; sem Q16: 0,60; sem Q17: 0,35). Os melhores casos, Q15 ou Q16, chegam a 0,60, ainda abaixo de 0,70; nenhuma retirada torna o construto aceitável. Resultados de QP2 devem ser lidos com cautela: o construto é pouco consistente nesta amostra.

### 5.3 Questões de pesquisa

| QP | Teste | n | p bruto | p Holm | Efeito | Margem de erro (p = 0,5) |
|---|---|---|---|---|---|---|
| QP1 | Spearman | 50 | 0,390 | 1,000 | ρ = −0,12 (IC95% −0,41 a 0,18) | ±13,9 p.p. |
| QP2 | Kruskal-Wallis | 50 | 0,670 | 1,000 | ε² = 0,016 (fraco) | ±13,9 p.p. |
| QP3 | Mann-Whitney | 13 | não calculado | — | — | ±27,2 p.p. |

**QP1.** Medianas de confiança por frequência: diária 3,50; quase diária 3,38; semanal 3,50; mensal 4,25 (n = 4); raramente 2,00 (n = 1). Não há associação detectável; o IC de ρ vai de −0,41 a 0,18, de modo que a amostra não exclui uma correlação negativa de tamanho médio.


![QP1: escore de confiança por frequência de uso (caixas = quartis; traço vermelho = mediana; pontos = respostas).](figuras/qp1.pdf)

**QP2.** Medianas de dependência: 1º–4º 2,75 (n = 25); 5º–8º 3,00 (n = 22); 9º+ 2,50 (n = 3). Dunn: p bruto 0,493 (1º–4º × 5º–8º), 0,683 (1º–4º × 9º+) e 0,465 (5º–8º × 9º+); todos 1,000 após Holm. Nenhum par significativo. O grupo de 9º+ (n = 3) é pequeno demais para qualquer leitura.


![QP2: escore de dependência por período do curso.](figuras/qp2.pdf)

**QP3.** Em Q9, 37 pessoas marcaram ambos os usos ou nenhum dos dois e ficam fora do recorte; restaram 1 (só gerar código) e 12 (só dúvidas). Com n = 1 o teste não tem sentido, e o painel exibe “—”. **A QP3 permanece sem resposta.** Marcar múltiplos usos é o padrão: 35 de 50 geram código, mas quase todos também tiram dúvidas.

### 5.4 Respostas abertas (Q20)

24 das 50 respostas válidas têm texto. Antes da codificação, o livro de códigos foi fechado em 8 categorias, com definição e exemplo para cada uma. Dois integrantes (A e B) codificaram **de forma independente**, marcando 0 ou 1 em cada categoria (uma resposta pode ter vários temas). Um livro fechado evita que o mesmo tema, escrito com nomes diferentes, conte como divergência.

**Concordância inicial.** Os dois marcaram exatamente o mesmo conjunto de categorias em **6 das 24 respostas (25%)**. Medida por categoria, o acordo foi de 86,5% das 192 marcações (24 respostas × 8 categorias), com κ de Cohen = 0,67. O percentual de respostas idênticas é baixo porque cada resposta tem até 8 chances de divergir. O acordo foi alto onde a categoria é objetiva (correção de erros, dependência, perda de base) e baixo em “apoio à compreensão” (κ = 0,05), que A marcou em 22 respostas e B em 15.

**Consenso.** As 18 respostas divergentes foram resolvidas aplicando as definições do livro de códigos por meio de regras de decisão: R1: velocidade só se o texto cita rapidez, agilidade, aceleração, produtividade ou economia de tempo. R2: apoio à compreensão só se cita explicar, tirar dúvidas, entender, ensinar ou interpretar (dizer que “facilita” ou “ajuda a estudar”, sem mais, não basta). R3: prática e aplicação se cita pôr a teoria em prática, aplicar, construir projetos ou resolver tarefas concretas. R4: dependência só se diz ficar dependente, usar como muleta ou pensar menos. R5: perda de base se diz que a IA atrapalha aprender, que perde a base ou que não entende o que ela fez. R6: uso no trabalho só com contexto profissional (emprego, empresa, estágio); “trabalhos” acadêmicos não contam. R7: outro só para tema que não cabe nas demais. Cada decisão está registrada, resposta a resposta, na planilha de codificação.

| Categoria | Marcadas por A | Marcadas por B | Acordo inicial | κ | **Consenso** (de 24) |
|---|---|---|---|---|---|
| Velocidade e produtividade | 17 | 13 | 75,0% | 0,48 | **13** (54%) |
| Apoio à compreensão | 22 | 15 | 62,5% | 0,05 | **15** (63%) |
| Prática e aplicação | 9 | 5 | 75,0% | 0,41 | **6** (25%) |
| Correção de erros | 3 | 3 | 100% | 1,00 | **3** (13%) |
| Dependência | 6 | 4 | 91,7% | 0,75 | **4** (17%) |
| Perda de base | 4 | 3 | 95,8% | 0,83 | **3** (13%) |
| Uso no trabalho | 2 | 1 | 95,8% | 0,65 | **1** (4%) |
| Outro | 1 | 0 | 95,8% | 0,00 | **0** (0%) |

**Leitura.** Depois do consenso, os temas mais frequentes são apoio à compreensão (15 de 24) e velocidade e produtividade (13 de 24); prática e aplicação aparece em 6. Dependência (4) e perda de base (3) são minoria, mas aparecem sempre ao lado de um benefício, como em “Ela me ajuda, porém fico dependente da mesma forma” e “me perco e fico sem saber o que ela fez”. Isso é coerente com os 56% que marcaram “ajudou muito” em Q19. A leitura é descritiva: 24 respostas voluntárias, de quem quis escrever, não representam a amostra inteira.

## 6. Desvios em relação ao protocolo

| # | Desvio | Motivo / efeito |
|---|---|---|
| 1 | Início da coleta em **16/11**, não 13/11 | Abertura do formulário depois do previsto. Reduz a janela, sem outro efeito conhecido. |
| 2 | Coleta estendida: 10 respostas após o fim previsto (7 em **25/11** e 3 em **26/11**; previsto até 23/11) | Tentativa de alcançar o mínimo de 50. As 10 estão no conjunto analisado. |
| 3 | Mínimo de **50 válidas** atingido só com as respostas após o prazo | Sem elas haveria 40 válidas. Com 50, a margem de pior caso é de ±13,9 p.p., a prevista no protocolo. |
| 4 | **QP3 não testada** | Grupo exclusivo “só gerar código” com n = 1. Resultado reportado como inconclusivo. |
| 5 | **α da dependência = 0,588** (< 0,70) | Protocolo previa reportar análise com/sem item; retirar Q15 ou Q16 sobe o α só até 0,60, então o construto é mantido com a ressalva. |
| 6 | Q20 codificada com **livro de códigos fechado** (8 categorias, marcação 0/1), e não com categorias livres | O protocolo previa codificação indutiva. Um livro fechado evita divergências só de nome entre os codificadores. Concordância inicial: 25% das respostas idênticas; κ = 0,67 por marcação; consenso por regras de decisão. |
| 7 | Mensagem de divulgação diferente da padrão (“alguns segundos”, “precisamos de 50 respostas”) | Redação informal; o tempo real mediano foi 2,4 min. Sem efeito conhecido nos dados. |

Nenhuma mudança foi feita no instrumento, nos critérios de descarte ou nos testes depois do início da coleta (todas as 52 respostas são da versão 1.0.0 do formulário). O protocolo foi entregue e versionado antes da primeira resposta (últimas alterações do protocolo em 12/11/2026; primeira resposta em 16/11/2026).

## 7. Ameaças à validade

- **Autosseleção e viés de canal:** quem respondeu tende a ser usuário frequente de IA (80% diário ou quase) e vem de grupos de WhatsApp; não generalizar.
- **Desejabilidade social:** possível subestimação do uso; 50% relatam restrições dos professores (Q8).
- **Autorrelato:** confiança e dependência são percepções, não desempenho.
- **Validade de construto:** dependência com α = 0,588.
- **Validade de conclusão:** n = 50, três testes, grupos desbalanceados (9º+ com 2; “só gerar código” com 1). Falta de significância ≠ ausência de efeito.
- **Respostas repetidas:** anonimato impede bloqueio total; mitigado por marcador no aparelho, descarte de idênticas e sinalização de quase-duplicatas (nenhuma encontrada).
- **Causalidade:** apenas associações.

## 8. Conclusões e trabalho futuro

Com 50 respostas válidas, não encontramos associação entre frequência de uso e confiança (QP1) nem diferença de dependência entre períodos (QP2), e a QP3 ficou sem resposta por desbalanceamento. A amostra é pequena, concentrada em usuários frequentes e com um construto (dependência) pouco consistente; os resultados são **exploratórios**. Em um novo ciclo: ampliar e diversificar a amostra (especialmente 9º período em diante), formular Q9 como escolha do uso *principal* para viabilizar a QP3, e revisar os itens de dependência.

## 9. Evidências da coleta

- Exportação bruta (CSV) com data e hora de cada resposta, gerada na aba “Exportação” do painel, sem dados pessoais.
- Capturas datadas dos canais de divulgação, com nomes de terceiros ocultados.
- Acesso ao painel e ao banco durante a apresentação (página “Evidências” do painel).
- Histórico de commits do repositório comprovando a entrega do protocolo antes da coleta.

**Divulgação.** Em 18/11/2026, às 19:07, um integrante publicou o convite em um grupo de estudantes de Engenharia de Software; em 19/11/2026, às 11:19, outro integrante repassou o link a um grupo de contatos, e uma pessoa respondeu às 11:50 que pediu a seus alunos que respondessem. Esses horários coincidem com as rajadas apontadas pelo monitoramento (18/11 a partir de 19:09 e 19/11 a partir de 11:50), o que as explica como compartilhamento em grupo, e não como automação.

![Divulgação em grupo de WhatsApp, 18/11/2026, 19:07.](evidencias/divulgacao-18-11.jpg){width=45%}

![Divulgação por mensagem repassada, 19/11/2026, 11:19.](evidencias/divulgacao-19-11.jpg)

**Observação sobre a mensagem.** O texto usado em 18/11 diz que o formulário leva “apenas alguns segundos” e que o grupo precisa de “pelo menos 50 respostas”, enquanto o protocolo previa uma mensagem padrão com tempo de cerca de 5 minutos. O tempo real mediano foi de 2,4 min. É um desvio menor na redação da divulgação (item 7 dos desvios).
