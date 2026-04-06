from botcity.web import By, WebBot
import time

class ExtratorWeb:
    """Responsável pela Fase 1: Coleta de Dados via Automação Web"""
    def __init__(self, bot_instance: WebBot, url):
        # Recebe a instância do BotCity injetada pelo Orquestrador
        self.bot = bot_instance 
        self.url = url

    def iniciar_extracao(self):
        print("Iniciando extração de dados no portal...")
        self.bot.browse(self.url)
        time.sleep(5)

        btn_download = self.bot.find_element('/html/body/app-root/ion-app/ion-router-outlet/app-home/ion-content/div[1]/div[2]/ion-button', By.XPATH)
        btn_download.click()

        inicio = time.perf_counter()
        while True:
            msg_download = self.bot.find_element("#alert-1-msg", By.CSS_SELECTOR)
            if not msg_download:
                break
            print("Aguardando o site processar os dados...")
            self.bot.wait(2000)

        self.bot.stop_browser()
        
        duracao = time.perf_counter() - inicio
        print(f"Download finalizado em {duracao:.2f} segundos.")
        