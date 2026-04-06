# Autor: Sannyer Cardoso Carvalho Nery
# Data de Criação: 05/04/2026
# Última Atualização: 05/04/2026

"""
Módulo principal de inicialização do robô (BotCity).
Configura o navegador e aciona o orquestrador para iniciar o pipeline RPA.
"""
from botcity.web import WebBot, Browser, By
from botcity.maestro import *
from OrquestradorRPA import OrquestradorRPA
from webdriver_browser.chrome import ChromeDriverManager

BotMaestroSDK.RAISE_NOT_CONNECTED = False


def main():
    """
    Função principal que configura o Maestro, inicializa o WebBot (Google Chrome),
    e executa o pipeline do OrquestradorRPA.
    """
    # Inicializa o BotMaestro a partir dos argumentos do sistema
    maestro = BotMaestroSDK.from_sys_args()
   
    # Obtém a execução atual
    execution = maestro.get_execution()

    print(f"Task ID is: {execution.task_id}")
    print(f"Task Parameters are: {execution.parameters}")

    # Instancia o robô web
    bot = WebBot()

    # Configura para exibir o navegador durante a execução (headless = False)
    bot.headless = False

    # Define o navegador a ser utilizado
    bot.browser = Browser.CHROME

    # Instala/configura o driver do Chrome
    bot.driver_path = ChromeDriverManager().install()

    # Inicializa o orquestrador passando a instância do bot
    robo = OrquestradorRPA(bot)

    # Executa todo o processo do RPA
    robo.executar_pipeline()

    # Aguarda 3 segundos antes de fechar
    bot.wait(3000)

    # Uncomment to mark this task as finished on BotMaestro
    maestro.finish_task(
         task_id=execution.task_id,
         status=AutomationTaskFinishStatus.SUCCESS,
         message="Task Finished OK.",
         total_items=0,
         processed_items=0,
         failed_items=0
     )

if __name__ == '__main__':
    main()