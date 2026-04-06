import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
import requests
from dotenv import load_dotenv
class Mensageiro:
    """Responsável pela Fase 4: Distribuição Multicanal"""
    def __init__(self):
        load_dotenv()
        self.remetente = os.getenv('EMAIL_REMETENTE')
        self.senha_email = os.getenv('EMAIL_SENHA')
        self.destinatarios = os.getenv('EMAIL_DESTINATARIO')
        self.token_bot = os.getenv('TELEGRAM_TOKEN')
        self.chat_ids = os.getenv('TELEGRAM_CHAT_ID')

    def disparar_email(self, arquivo_pdf, ano):
        if not all([self.remetente, self.senha_email, self.destinatarios]):
            print("Credenciais de E-mail ausentes no .env. Pulando envio.")
            return

        try:
            msg = MIMEMultipart()
            msg['From'] = self.remetente
            msg['To'] = self.destinatarios
            msg['Subject'] = f'Relatório COVID-19 Automatizado - {ano}'
            
            corpo = "Olá equipe,\n\nSegue em anexo o relatório epidemiológico atualizado com as análises da COVID-19.\n\nE-mail automatizado."
            msg.attach(MIMEText(corpo, 'plain'))

            with open(arquivo_pdf, 'rb') as f:
                anexo = MIMEApplication(f.read(), _subtype="pdf")
                anexo.add_header('Content-Disposition', 'attachment', filename=arquivo_pdf)
                msg.attach(anexo)

            with smtplib.SMTP('smtp.gmail.com', 587) as server:
                server.starttls()
                server.login(self.remetente, self.senha_email)
                lista_emails = [email.strip() for email in self.destinatarios.split(',')]
                server.sendmail(self.remetente, lista_emails, msg.as_string())
                
            print(f"E-mail enviado com sucesso para: {lista_emails}")
        except Exception as e:
            print(f"Erro ao enviar e-mail: {e}")

    def disparar_telegram(self, arquivo_pdf):
        if not all([self.token_bot, self.chat_ids]):
            print("redenciais de Telegram ausentes no .env. Pulando envio.")
            return

        lista_chats = [chat.strip() for chat in self.chat_ids.split(',')]
        url = f"https://api.telegram.org/bot{self.token_bot}/sendDocument"
        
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