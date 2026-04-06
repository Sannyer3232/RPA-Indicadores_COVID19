# Autor: Sannyer Cardoso Carvalho Nery
# Data de Criação: 05/04/2026
# Última Atualização: 05/04/2026

"""
Módulo responsável pela geração de gráficos a partir dos dados processados.
"""
import matplotlib.pyplot as plt
import os
from pathlib import Path

class GeradorGraficos:
    """Responsável por plotar e salvar os gráficos estatísticos."""
    
    def __init__(self):
        """
        Inicializa o gerador de gráficos, criando o diretório temporário para salvar as imagens.
        """
        self.pasta_graficos = Path('graficos_temp')
        self.pasta_graficos.mkdir(exist_ok=True) # Cria a pasta se não existir

    def desenhar_graficos(self, ano_recente, df_nac, df_reg, df_top, df_mes):
        """
        Gera e salva todos os gráficos necessários para o relatório.

        Args:
            ano_recente (int): O ano mais recente presente nos dados.
            df_nac (pd.DataFrame): DataFrame com dados nacionais anuais.
            df_reg (pd.DataFrame): DataFrame com dados regionais anuais.
            df_top (pd.DataFrame): DataFrame com as top 5 cidades.
            df_mes (pd.DataFrame): DataFrame com evolução mensal nacional do último ano.
        """
        print("\nGerando gráficos...")

        # Gráfico 1: Evolução Nacional Anual
        plt.figure(figsize=(8, 5))
        plt.bar(df_nac['ano'].astype(str), df_nac['casosNovos'], color='#1f77b4')
        plt.title('Evolução Anual de Casos Novos (Brasil)', fontsize=14, pad=15)
        plt.ylabel('Quantidade de Casos', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.tight_layout()
        plt.savefig(self.pasta_graficos / '1_nacional_anual.png')
        plt.close()

        # Gráfico 2: Evolução Regional Anual
        plt.figure(figsize=(10, 6))
        for regiao in df_reg['regiao'].unique():
            df_temp = df_reg[df_reg['regiao'] == regiao]
            plt.plot(df_temp['ano'].astype(str), df_temp['casosNovos'], marker='o', linewidth=2, label=regiao)
        plt.title('Evolução Anual de Casos Novos por Região', fontsize=14, pad=15)
        plt.ylabel('Quantidade de Casos', fontsize=12)
        plt.legend(title="Regiões")
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.tight_layout()
        plt.savefig(self.pasta_graficos / '2_regional_anual.png')
        plt.close()

        # Gráfico 3: Top 5 Cidades com mais casos novos no último ano
        plt.figure(figsize=(10, 5))
        cidades_labels = df_top['municipio'] + ' - ' + df_top['estado']
        plt.barh(cidades_labels[::-1], df_top['casosNovos'][::-1], color='#ff7f0e')
        plt.title(f'Top 5 Cidades com Mais Casos Novos ({ano_recente})', fontsize=14, pad=15)
        plt.tight_layout()
        plt.savefig(self.pasta_graficos / '3_top5_cidades.png')
        plt.close()

        # Gráfico 4: Evolução Mensal no último ano
        plt.figure(figsize=(10, 5))
        plt.plot(df_mes['mes'], df_mes['casosNovos'], marker='s', color='#2ca02c', linewidth=2)
        plt.title(f'Evolução Mensal de Casos Novos no Brasil ({ano_recente})', fontsize=14, pad=15)
        plt.xticks(range(1, 13), ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'])
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.tight_layout()
        plt.savefig(self.pasta_graficos / '4_nacional_mensal.png')
        plt.close()

    def limpar_imagens(self):
        """
        Apaga as imagens e a pasta de gráficos temporária gerados após o uso no relatório.
        """
        for imagem in self.pasta_graficos.glob('*.png'):
            os.remove(imagem)
        os.rmdir(self.pasta_graficos)
