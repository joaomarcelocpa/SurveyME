# Hospedar o painel

O painel é uma aplicação Streamlit e precisa de um servidor Python sempre ligado. Não roda na Vercel (onde está o formulário).

## Streamlit Community Cloud (mais simples)

1. No repositório do GitHub, confirme que `dashboard/requirements.txt` está atualizado.
2. Em <https://share.streamlit.io>, crie um app a partir do repositório, branch `main`, arquivo principal `dashboard/app.py`.
3. Em **Advanced settings → Secrets**, informe (nunca no repositório):

```toml
DATABASE_URL_RO = "postgresql://survey_ro:SENHA@HOST/neondb?sslmode=require"
SURVEY_TABLE = "responses"
SURVEY_PUBLICO = "1"
```

4. Escolha a versão de Python aceita pelo serviço e, se necessário, restrinja o acesso por e-mail nas configurações de compartilhamento.

`SURVEY_PUBLICO=1` desativa na versão publicada a exportação de respostas, o texto livre (Q20) e o download do CSV de evidência. Esses recursos continuam disponíveis no painel local.

## Cuidados

- Use sempre o usuário somente leitura (`survey_ro`).
- A página Monitoramento lê a pasta de backups do computador local; na nuvem ela mostrará apenas o aviso de backup ausente.
- Desligue a hospedagem e revogue a senha do `survey_ro` até 31/12/2026, junto com a exclusão dos dados.
- Plano B sem banco: a página Apresentação gera um HTML offline com os slides.
