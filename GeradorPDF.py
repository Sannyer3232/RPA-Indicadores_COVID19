from fpdf import FPDF
from datetime import datetime

class GeradorPDF(FPDF):
    """Responsável pela Fase 3: Consolidação do Relatório Visual"""
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Relatório Epidemiológico Automatizado - COVID-19', ln=True, align='C')
        self.set_font('Arial', 'I', 10)
        data_atual = datetime.now().strftime('%d/%m/%Y %H:%M')
        self.cell(0, 10, f'Gerado em: {data_atual}', ln=True, align='C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', align='C')

    def construir_relatorio(self, ano_recente, pasta_graficos):
        print("\nIniciando a consolidação do relatório PDF...")
        self.add_page()
        self.set_auto_page_break(auto=True, margin=15)

        # Página 1
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, '1. Evolução Histórica Nacional e por Região', ln=True)
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 7, 'Este capítulo apresenta a evolução anual dos novos casos confirmados em todo o território nacional e a distribuição detalhada pelas cinco regiões do país.')
        self.ln(5)
        self.image(str(pasta_graficos / '1_nacional_anual.png'), x=15, w=180)
        self.ln(5)
        self.image(str(pasta_graficos / '2_regional_anual.png'), x=15, w=180)

        # Página 2
        self.add_page()
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, f'2. Análise Detalhada do Ano de {ano_recente}', ln=True)
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 7, f'Abaixo, destacamos as 5 cidades com maior incidência de novos casos no último ano processado ({ano_recente}), seguido pela curva de evolução mensal nacional.')
        self.ln(5)
        self.image(str(pasta_graficos / '3_top5_cidades.png'), x=15, w=180)
        self.ln(5)
        self.image(str(pasta_graficos / '4_nacional_mensal.png'), x=15, w=180)

        nome_pdf = f"Relatorio_COVID_Final_{ano_recente}.pdf"
        self.output(nome_pdf)
        print(f"Relatório PDF gerado com sucesso: {nome_pdf}")
        return nome_pdf