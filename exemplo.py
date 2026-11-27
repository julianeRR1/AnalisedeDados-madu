import pandas as pd 

idades_lista = [25, 30, 22, 28]

idades_series = pd.Series([25, 30, 22, 28])

print(f"lista:\n(idades_lista)\n")
print(f"Series:\n(idades_series)")

notas = pd.Series([9.5, 8.0, 7.5, 9.0], index=['João', 'Maria', 'Pedro', 'Ana'])

print(notas['Maria'])           # Acessando a nota da Maria pelo rotulo
print(notas.iloc[2])            # Acessando a nota de Pedro pela posiçao
print(notas.mean())             # Calculando a média das notas 
print(notas[notas > 8])         # Filtrando notas maiores que 8 
print(notas.describe())         # Estatisticas descritivas das notas

# Operações aritmeticas e entre duas series

# Aumentar todas as notas em 10% de uma vez só
notas_ajustadas = notas * 1.10
print(notas_ajustadas)

# Comparar com uma segunda series
notas_exames_final = pd.Series([10, 7.5, 8.0, 9.5], index=['Joao', 'Maria', 'Pedro', 'Ana'])
DIFERENCA = notas_exames_final - notas_ajustadas

print(DIFERENCA)

# Dataframe: Lendo planilha do Excel

df = pd.read_excel('base_invest.xlsx')   # Le a planilha Excel da pasta

print=(df.head())                        # Exibe as 5 primeiras linhas 

df_Transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')

df_Ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

print(df_Transacoes.head())
print(df_Ativo.head())

