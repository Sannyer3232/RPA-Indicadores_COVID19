# Autor: Sannyer Cardoso Carvalho Nery
# Data de Criação: 05/04/2026
# Última Atualização: 05/04/2026

"""
Módulo para envio de mensagens e arquivos (E-mail e Telegram).
"""
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
import requests
from dotenv import load_dotenv

class Mensageiro:
    """Responsável pela Fase 4: Distribuição Multicanal."""
    
    def __init__(self):
        """
        Inicializa o Mensageiro carregando as variáveis de ambiente (.env)
        necessárias para autenticação de E-mail e Telegram.
        """
        load_dotenv()
        self.remetente = os.getenv('EMAIL_REMETENTE')
        self.senha_email = os.getenv('EMAIL_SENHA')
        self.destinatarios = os.getenv('EMAIL_DESTINATARIO')
        self.token_bot = os.getenv('TELEGRAM_TOKEN')
        self.chat_ids = os.getenv('TELEGRAM_CHAT_ID')

    def disparar_email(self, arquivo_pdf, ano):
        """
        Envia o relatório em anexo por e-mail utilizando SMTP do Gmail.

        Args:
            arquivo_pdf (str): Caminho para o arquivo PDF gerado.
            ano (int): Ano de referência para o assunto do e-mail.
        """
        if not all([self.remetente, self.senha_email, self.destinatarios]):
            print("Credenciais de E-mail ausentes no .env. Pulando envio.")
            return

        try:
            # Configura cabeçalhos do e-mail
            msg = MIMEMultipart()
            msg['From'] = self.remetente
            msg['To'] = self.destinatarios
            msg['Subject'] = f'Relatório COVID-19 Automatizado - {ano}'
            
            # Corpo do e-mail
            corpo = "Olá equipe,\n\nSegue em anexo o relatório epidemiológico atualizado com as análises da COVID-19.\n\nE-mail automatizado."
            msg.attach(MIMEText(corpo, 'plain'))

            # Anexa o arquivo PDF
            with open(arquivo_pdf, 'rb') as f:
                anexo = MIMEApplication(f.read(), _subtype="pdf")
                anexo.add_header('Content-Disposition', 'attachment', filename=arquivo_pdf)
                msg.attach(anexo)

            # Envia via SMTP (Gmail)
            with smtplib.SMTP('smtp.gmail.com', 587) as server:
                server.starttls()
                server.login(self.remetente, self.senha_email)
                lista_emails = [email.strip() for email in self.destinatarios.split(',')]
                server.sendmail(self.remetente, lista_emails, msg.as_string())
                
            print(f"E-mail enviado com sucesso para: {lista_emails}")
        except Exception as e:
            print(f"Erro ao enviar e-mail: {e}")

    def disparar_telegram(self, arquivo_pdf):
        """
        Envia o relatório em anexo para contatos ou grupos no Telegram.

        Args:
            arquivo_pdf (str): Caminho para o arquivo PDF gerado.
        """
        if not all([self.token_bot, self.chat_ids]):
            print("Credenciais de Telegram ausentes no .env. Pulando envio.")
            return

        lista_chats = [chat.strip() for chat in self.chat_ids.split(',')]
        url = f"https://api.telegram.org/bot{self.token_bot}/sendDocument"
        
        # Envia a mensagem com anexo para cada chat ID listado
        for chat_id in lista_chats:
            try:
                with open(arquivo_pdf, 'rb') as f:
                    arquivos = {'document': f}
                    dados = {
                        'chat_id': chat_id, 
                        'caption': '*Relatório Diário COVID-19*\n\nAqui está o consolidado mais recente.',
                        'parse_mode': 'Markdown'
                    }
                    resposta = requests.post(url, data=dados, files=arquivos)
                    
                if resposta.status_code == 200:
                    print(f"Relatório enviado no Telegram (ID: {chat_id})")
                else:
                    print(f"Falha no Telegram (ID: {chat_id}): {resposta.text}")
            except Exception as e:
                print(f"Erro na conexão com o Telegram para o ID {chat_id}: {e}")
