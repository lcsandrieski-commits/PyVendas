#importar a base de dados
import pandas as pd
import smtplib

tabela_vendas = pd.read_excel('Vendas.xlsx')

#visualizar a base de dados
pd.set_option('display.max_columns', None)
print(tabela_vendas)
print('-' * 50)

#faturamento por loja
faturamento = tabela_vendas[['ID Loja', 'Valor Final']].groupby('ID Loja').sum()
print(faturamento)
print('-' * 50)

#quantidade de produtos vendidos por loja
quantidade = tabela_vendas[['ID Loja', 'Quantidade']].groupby('ID Loja').sum()
print(quantidade)
print('-' * 50)

#ticket médio por produto em cada loja
ticket_medio = (faturamento['Valor Final'] /quantidade['Quantidade']).to_frame()
ticket_medio = ticket_medio.rename(columns={0: 'Ticket Médio'})
print(ticket_medio)
print('-' * 50)

#enviar um email com o relatorio
from email.message import EmailMessage
def formatar_reais(valor):
    return f'R$ {valor:,.2f}'
corpo = f'''
<p>Prezados,</p>
<p>Segue o Relatório de Vendas por Loja.</p>
<p><b>Faturamento:</b></p>
{faturamento.to_html(formatters={'Valor Final': formatar_reais})}
<p><b>Quantidade Vendida:</b></p>
{quantidade.to_html()}
<p><b>Ticket Médio dos Produtos em cada Loja:</b></p>
{ticket_medio.to_html(formatters={'Ticket Médio': formatar_reais})}
<p>Qualquer dúvida estou à disposição.</p>
<p>Att.</p>
<p>Lucas</p>
'''
msg = EmailMessage()
msg['From'] = 'seu-email@gmail.com'
msg['To'] = 'destinatario@gmail.com'
msg['Subject'] = 'Relatório de Vendas por Loja'
msg.set_content(corpo, subtype='html')

with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
    smtp.login('seu-email@gmail.com', 'COLOQUE-A-SENHA-DE-APP-AQUI')
    smtp.send_message(msg)

print('E-mail enviado!')