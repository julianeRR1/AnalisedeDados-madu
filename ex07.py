import sqlite3 
import pandas as pd 
# 1. conecta (ou cria) o banco local vendas_online.db

conexao = sqlite3.connect('vendas.online.db')

# 2. le as CsVs e salva como tabelas no sqlite

pd.read_csv('vendas_clientes.csv').to_sql('clientes', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_pedidos.csv').to_sql('pedidos', conexao, if_exists='replace',index=False)
pd.read_csv('vendas_produtos.csv').to_sql('produtos', conexao, if_exists='replace',index=False)

print('Banco atualizado com clientes, pedido e produtos!')

query = ''' SELECT c.nome, p.data_pedido, p.valor_total
 FROM clientes c
  JOIN pedidos p ON c.id_cliente = p.id_cliente
    '''
df_resultado = pd.read_sql_query(query, conexao)

print(df_resultado.head())
# Saidas esperadas- 0:Ana silva | 2024-01-10 | 1250.00 * 1: Eva Souza | 2024-01-11 | 4500.00

#1. Clientes vem do banco SQLite | pedidos vem direto do csv 
df_clientes = pd.read_sql_query('SELECT * FROM Clientes', conexao)
df_pedidos = pd.read_csv('vendas_pedidos.csv')

#2. unindo os dois DataFRAMEs pela coluna em comum (id_cliente)
df_unido = pd.merge(df_clientes, df_pedidos, on='id_cliente', how='inner')
print("\nResultado com MERGE")
print(df_unido[['nome', 'data_pedido', 'valor_total']].head())

query = ''' 
SELECT c.nome AS cliente, pr.nome AS  produtos, p.valor_total
FROM pedidos p
JOIN clientes c ON  p.id_cliente = c.id_cliente
JOIN produtos pr ON p.id_produto = pr.id_produto
LIMIT 5;
 '''
df_resultado = pd.read_sql_query(query, conexao)
print("\nResultado com JOIN de 3 tabelas")
print(df_resultado)

