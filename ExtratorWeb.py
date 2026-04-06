# Autor: Sannyer Cardoso Carvalho Nery
# Data de Criação: 05/04/2026
# Última Atualização: 05/04/2026

"""
Módulo responsável pela automação web e extração de dados do portal COVID-19.
"""
from botcity.web import By, WebBot
import time

class ExtratorWeb:
    """Responsável pela Fase 1: Coleta de Dados via Automação Web."""
    
    def __init__(self, bot_instance: WebBot, url):
        """
        Inicializa o extrator web.

        Args:
            bot_instance (WebBot): Instância do BotCity injetada pelo Orquestrador.
            url (str): URL do portal de onde os dados serão extraídos.
        """
        self.bot = bot_instance 
        self.url = url

    def iniciar_extracao(self):
        """
        Acessa a URL configurada, navega na página e realiza o download
        do arquivo contendo os dados da COVID-19.
        """
        print("Iniciando extração de dados no portal...")
        self.bot.browse(self.url)
        time.sleep(5) # Aguarda o carregamento inicial da página

        # Encontra e clica no botão de download utilizando XPath
        btn_download = self.bot.find_element('/html/body/app-root/ion-app/ion-router-outlet/app-home/ion-content/div[1]/div[2]/ion-button', By.XPATH)
        btn_download.click()

        inicio = time.perf_counter()
        
        # Loop de espera para o processamento do download pelo site
        while True:
            msg_download = self.bot.find_element("#alert-1-msg", By.CSS_SELECTOR)
            # Se a mensagem de alerta/processamento sumir, consideramos o download iniciado
            if not msg_download:
                break
            print("Aguardando o site processar os dados...")
            self.bot.wait(2000)

        # Para o navegador após garantir o download
        self.bot.stop_browser()
        
        duracao = time.perf_counter() - inicio
        print(f"Download finalizado em {duracao:.2f} segundos.")