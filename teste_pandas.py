
import pandas as pd

dados = {
    'Produto' : ['Notebook', 'Mouse', 'Teclado', 'Monitor', 'Headset'],
    'Quantidade' : [10, 25, 15, 8, 12], 
    'Preço Unitário': [3500, 120, 200, 800, 250]

}

vendas = pd.DataFrame(dados)

vendas['Total'] = vendas['Quantidade'] * vendas['Preço Unitário']

total_geral = vendas ['Total'].sum()
media_preco = vendas ['Preço Unitário'].mean()

print('Relatório de Vendas')
print(vendas)
print(f'\n Total Geral: R${total_geral:,.2f}')
print(f"Média de Preço Unitário: R${media_preco:,.2f}")

vendas.to_csv('relatorio_vendas.csv', index=False)
print("\n Arquivo 'relatorio_vendas.csv' gerado com sucesso!")