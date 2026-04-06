# Autor: Sannyer Cardoso Carvalho Nery
# Data de Criação: 05/04/2026
# Última Atualização: 05/04/2026

"""
Módulo principal de orquestração do fluxo de trabalho RPA.
Coordenador das fases do processo: Extração, Processamento, Gráficos, PDF e Envio.
"""
from ExtratorWeb import ExtratorWeb
from ProcessadorDados import ProcessadorDados
from GeradorGraficos import GeradorGraficos
from GeradorPDF import GeradorPDF
from Mensageiro import Mensageiro
import os

class OrquestradorRPA:
    """Responsável por orquestrar e integrar as diferentes etapas da automação."""
    
    def __init__(self, bot_instance):
        """
        Inicializa o Orquestrador recebendo a instância do BotCity.

        Args:
            bot_instance (WebBot): Instância do WebBot para controle do navegador.
        """
        self.bot = bot_instance

    def executar_pipeline(self):
        """
        Executa sequencialmente o pipeline RPA gerindo a extração, tratamento, 
        criação do relatório e distribuição das informações.
        """
        try:
            print("=== INICIANDO ROBÔ RPA ===")
            
            # Fase 1: Coleta (Passando o self.bot para o Extrator)
            extrator = ExtratorWeb(self.bot, 'https://covid.saude.gov.br/')
            extrator.iniciar_extracao()

            # Fase 2: Processamento e Limpeza de Dados
            processador = ProcessadorDados()
            processador.descompactar_arquivos()
            ano, df_nac, df_reg, df_top, df_mes = processador.processar_bases()

            # Fase 3: Gerar Recursos Visuais (Gráficos) e Consolidação em PDF
            graficos = GeradorGraficos()
            graficos.desenhar_graficos(ano, df_nac, df_reg, df_top, df_mes)

            gerador_pdf = GeradorPDF()
            nome_arquivo_pdf = gerador_pdf.construir_relatorio(ano, graficos.pasta_graficos)

            # Fase 4: Distribuição dos Relatórios via Email e Telegram
            print("\nIniciando envio do relatório...")
            mensageiro = Mensageiro()
            mensageiro.disparar_email(nome_arquivo_pdf, ano)
            mensageiro.disparar_telegram(nome_arquivo_pdf)

            # Limpeza do ambiente: apagar arquivos e pastas temporárias
            print("\nLimpando arquivos temporários...")
            graficos.limpar_imagens()

            if os.path.exists(nome_arquivo_pdf):
                os.remove(nome_arquivo_pdf)
                print(f"Relatório PDF ({nome_arquivo_pdf}) apagado do disco.")
            
            print("\n=== PROCESSO FINALIZADO COM SUCESSO ===")
            
        except Exception as erro:
            print(f"\n Erro crítico durante a execução do robô: {erro}")
