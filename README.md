# PyVendas — Vendas Insights

Relatório automático de vendas por loja, feito em Python como projeto pessoal para praticar e compor meu repositório no GitHub.

O script lê o arquivo `Vendas.xlsx`, calcula o faturamento, a quantidade vendida e o ticket médio por loja, e envia o relatório por e-mail.

## O que o projeto faz

- Lê `Vendas.xlsx` com pandas
- Calcula por loja:
  - Faturamento total
  - Quantidade de produtos vendidos
  - Ticket médio
- Monta o relatório em HTML
- Envia por e-mail com Gmail (SMTP)

## Arquivos

- `MeuProjeto.py` — script principal
- `Vendas.xlsx` — base de vendas
- `.gitignore` — ignora `.venv/` e `__pycache__/`

## Como rodar

1. Abra o projeto no PyCharm
2. Instale as dependências, se precisar:
   ```bash
   pip install pandas openpyxl
   ```
3. Rode `MeuProjeto.py`
4. Se tudo der certo, aparece no terminal:
   ```
   E-mail enviado!
   ```

## E-mail

O envio usa o Gmail com senha de app do Google, e não a senha normal da conta.

No código, deixe os dados assim, com placeholders:

- Remetente: `seu-email@gmail.com`
- Destinatário: `destinatario@gmail.com`
- Senha: `COLOQUE_A_SENHA_DE_APP_AQUI`

Nunca suba para o GitHub a versão com o seu e-mail real e a senha de app real. Esses dados ficam só na sua cópia local.

## Tecnologias

- Python
- pandas
- openpyxl
- smtplib (Gmail SMTP, porta 465)
