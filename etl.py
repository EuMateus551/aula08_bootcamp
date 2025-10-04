import pandas as pd
import os
import glob

#Função Extract para ler os dados dos arquivos json

def extrair_dados(pasta: str) -> pd.DataFrame:
    arquivos_json = glob.glob(os.path.join(pasta, '*.json'))
    lista_dataframe = [pd.read_json(arquivo) for arquivo in arquivos_json]
    lista_dataframe_total = pd.concat(lista_dataframe, ignore_index=True)
    return lista_dataframe_total

#Função para transformar os dados
def calcular_total_de_vendas(dataframe_novo: pd.DataFrame) -> pd.DataFrame:
    dataframe_novo["total_vendas"] = dataframe_novo["Quantidade"] * dataframe_novo["Venda"]
    return dataframe_novo

def carregar_dados(df: pd.DataFrame, formatos: list):

    for formato in formatos:
        if formato == 'csv':
            df.to_csv("dados.csv", index=False)
        elif formato == 'parquet':
            df.to_parquet( "dados.parquet", index=False)

def pipeline(pasta_entrada: str, formato_saida: str):
    dados = extrair_dados(pasta_entrada)
    dados_transformados = calcular_total_de_vendas(dados)
    carregar_dados(dados_transformados, formato_saida)