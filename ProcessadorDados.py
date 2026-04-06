from pathlib import Path
import zipfile
import shutil
import pandas as pd
import os

class ProcessadorDados:
    """Responsável pela Fase 2: Manipulação e Limpeza de Dados"""
    def __init__(self, pasta_base='.'):
        self.pasta = Path(pasta_base)
        self.pasta_csv = self.pasta / 'csv'

    def descompactar_arquivos(self):
        arquivos_zip = list(self.pasta.glob("*.zip"))
        if not arquivos_zip:
            raise FileNotFoundError("Nenhum arquivo ZIP encontrado para processamento.")
        
        path_zipfile = arquivos_zip[0]
        with zipfile.ZipFile(path_zipfile, 'r') as zip_ref:
            zip_ref.extractall(self.pasta_csv)
            print(f'Arquivos extraídos em: {self.pasta_csv}')
        
        os.remove(path_zipfile)

    def processar_bases(self):
        print("\nIniciando consolidação e limpeza de dados no Pandas...")
        lista_dataframes = []
        arquivos_csv = list(self.pasta_csv.glob('*.csv'))

        for arquivo in arquivos_csv:
            df = pd.read_csv(arquivo, sep=';', encoding='utf-8')
            lista_dataframes.append(df)
            os.remove(arquivo)

        df_final = pd.concat(lista_dataframes, ignore_index=True)
        print(f'Total de linhas brutas consolidadas: {len(df_final)}')

        # Estruturação Temporal
        df_final['data'] = pd.to_datetime(df_final['data'])
        df_final['ano'] = df_final['data'].dt.year
        df_final['mes'] = df_final['data'].dt.month
        ano_recente = df_final['ano'].max()

        # Criação das visões de negócio
        df_nacional = df_final[df_final['regiao'] == 'Brasil']
        df_ano_nacional = df_nacional.groupby('ano')['casosNovos'].sum().reset_index()

        df_estados = df_final[(df_final['regiao'] != 'Brasil') & (df_final['municipio'].isnull())]
        df_ano_regiao = df_estados.groupby(['regiao', 'ano'])['casosNovos'].sum().reset_index()

        df_cidades = df_final[(df_final['municipio'].notnull()) & (df_final['ano'] == ano_recente)]
        df_top5 = df_cidades.groupby(['estado', 'municipio'])['casosNovos'].sum().reset_index()
        df_top5 = df_top5.sort_values(by='casosNovos', ascending=False).head(5)

        df_mes_nacional = df_nacional[df_nacional['ano'] == ano_recente]
        df_mes_nacional = df_mes_nacional.groupby('mes')['casosNovos'].sum().reset_index()

        # Limpeza da pasta temporária
        shutil.rmtree(self.pasta_csv)

        return ano_recente, df_ano_nacional, df_ano_regiao, df_top5, df_mes_nacional