# RPA Covid-19 Dashboard e Relatório

Este é um projeto de Automação Robótica de Processos (RPA) desenvolvido em Python utilizando o framework **BotCity**. O objetivo principal do robô é extrair dados atualizados sobre a COVID-19 do portal oficial do Ministério da Saúde, processar esses dados, gerar gráficos analíticos, consolidá-los em um relatório PDF e, por fim, distribuí-lo automaticamente via E-mail e Telegram.

## 🚀 Arquitetura e Fluxo do Processo

O projeto é orquestrado por uma classe principal (`OrquestradorRPA.py`) que divide a automação nas seguintes fases:

1.  **Fase 1: Coleta de Dados (`ExtratorWeb.py`)**
    *   Acessa o portal [Painel Coronavírus (Saúde)](https://covid.saude.gov.br/).
    *   Navega pela interface web e aciona o download da base de dados mais recente.
2.  **Fase 2: Processamento e Limpeza (`ProcessadorDados.py`)**
    *   Descompacta os arquivos baixados.
    *   Utiliza a biblioteca Pandas para tratar, consolidar e preparar as visões de dados (Nacional, Regional, Top Estados, Mensal).
3.  **Fase 3: Geração de Gráficos e PDF (`GeradorGraficos.py` e `GeradorPDF.py`)**
    *   Gera gráficos analíticos (Matplotlib) com base nos dados processados.
    *   Constrói um relatório formatado em PDF (FPDF) inserindo os gráficos gerados.
4.  **Fase 4: Distribuição (`Mensageiro.py`)**
    *   Envia o relatório PDF gerado por E-mail.
    *   Envia o relatório PDF gerado para um canal/chat do Telegram.
5.  **Fase 5: Limpeza do Ambiente**
    *   Exclui os arquivos temporários, planilhas baixadas, imagens dos gráficos e o próprio PDF após o envio.

## 📋 Pré-requisitos

Antes de começar, você precisará ter instalado em sua máquina as seguintes ferramentas:

*   [Python 3.10+](https://www.python.org/downloads/)
*   [Google Chrome](https://www.google.com/intl/pt-BR/chrome/) (O WebBot utiliza o ChromeDriver)
*   Uma conta no Telegram (e o Token do Bot criado via BotFather, se desejar testar a Fase 4)
*   Conta de E-mail configurada para envio (ex: Gmail com senha de aplicativo)

## 🔧 Instalação

1.  Clone o repositório ou baixe os arquivos do projeto.
2.  Navegue até a pasta raiz do projeto (`rpa_covid19`).
3.  Recomenda-se a criação de um ambiente virtual (venv):
    ```bash
    python -m venv .venv
    # Ativar no Windows:
    .venv\Scripts\activate
    # Ativar no Linux/Mac:
    source .venv/bin/activate
    ```
4.  Instale as dependências necessárias através do arquivo `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```

### Configuração de Variáveis de Ambiente

O projeto utiliza variáveis de ambiente para armazenar credenciais sensíveis (E-mail e Telegram). Crie um arquivo chamado `.env` na raiz do projeto (`rpa_covid19`) e preencha com as suas informações.

*Exemplo de estrutura do `.env`:*
```env
# Configurações de E-mail
EMAIL_SENDER=seu_email@gmail.com
EMAIL_PASSWORD=sua_senha_de_aplicativo_do_gmail
EMAIL_RECEIVER=email_destino@gmail.com

# Configurações do Telegram
TELEGRAM_BOT_TOKEN=seu_token_gerado_no_botfather
TELEGRAM_CHAT_ID=seu_chat_id
```

## ⚙️ Execução

Para iniciar o robô, basta executar o arquivo principal `bot.py`:

```bash
python bot.py
```

Você acompanhará no terminal (console) os logs de execução, indicando o início de cada fase do Orquestrador.

## 🛠️ Tecnologias Utilizadas

*   **[Python](https://www.python.org/)** - Linguagem principal.
*   **[BotCity Web](https://botcity.dev/)** - Framework RPA para automação web.
*   **[Pandas](https://pandas.pydata.org/)** - Processamento e análise de dados.
*   **[Matplotlib](https://matplotlib.org/)** - Criação de gráficos estáticos.
*   **[FPDF](https://pyfpdf.readthedocs.io/en/latest/)** - Geração do documento PDF.
*   **[Python-dotenv](https://pypi.org/project/python-dotenv/)** - Gerenciamento de variáveis de ambiente.
*   **[Requests](https://requests.readthedocs.io/)** - Integração com a API do Telegram.

## 👤 Autor

*   **Sannyer Cardoso Carvalho Nery**
*   Data de Criação: 05/04/2026
