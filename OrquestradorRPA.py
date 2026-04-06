from ExtratorWeb import ExtratorWeb
from ProcessadorDados import ProcessadorDados
from GeradorGraficos import GeradorGraficos
from GeradorPDF import GeradorPDF
from Mensageiro import Mensageiro
import os

class OrquestradorRPA:
    def __init__(self, bot_instance):
        self.bot = bot_instance

    def executar_pipeline(self):
        try:
            print("=== INICIANDO ROBÔ RPA ===")
            
            # Fase 1: Coleta (Passando o self.bot para o Extrator)
            extrator = ExtratorWeb(self.bot, 'https://covid.saude.gov.br/')
            extrator.iniciar_extracao()

            # Fase 2: Processamento (Continua igual)
            processador = ProcessadorDados()
            processador.descompactar_arquivos()
            ano, df_nac, df_reg, df_top, df_mes = processador.processar_bases()

            # Gerar Recursos Visuais (Continua igual)
            graficos = GeradorGraficos()
            graficos.desenhar_graficos(ano, df_nac, df_reg, df_top, df_mes)

            # Fase 3: Consolidação (Continua igual)
            gerador_pdf = GeradorPDF()
            nome_arquivo_pdf = gerador_pdf.construir_relatorio(ano, graficos.pasta_graficos)

            # Fase 4: Distribuição (Continua igual)
            print("\nIniciando envio do relatório...")
            mensageiro = Mensageiro()
            mensageiro.disparar_email(nome_arquivo_pdf, ano)
            mensageiro.disparar_telegram(nome_arquivo_pdf)

            # Limpeza (Continua igual)
            print("\nLimpando arquivos temporários...")
            graficos.limpar_imagens()

            if os.path.exists(nome_arquivo_pdf):
                os.remove(nome_arquivo_pdf)
                print(f"Relatório PDF ({nome_arquivo_pdf}) apagado do disco.")

            
            print("\n=== PROCESSO FINALIZADO COM SUCESSO ===")
            
        except Exception as erro:
            print(f"\n Erro crítico durante a execução do robô: {erro}")