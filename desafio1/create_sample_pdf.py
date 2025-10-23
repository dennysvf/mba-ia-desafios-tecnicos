"""
Script para criar PDF de exemplo sobre a empresa SuperTechIABrazil
Requer: pip install reportlab
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from datetime import datetime

def create_sample_pdf():
    """Cria um PDF de exemplo sobre a empresa SuperTechIABrazil"""
    
    # Criar documento
    doc = SimpleDocTemplate(
        "document.pdf",
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18,
    )
    
    # Container para elementos
    story = []
    
    # Estilos
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name='Justify',
        parent=styles['BodyText'],
        alignment=TA_JUSTIFY,
    ))
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='#1a1a1a',
        spaceAfter=30,
        alignment=TA_CENTER,
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor='#2c3e50',
        spaceAfter=12,
        spaceBefore=12,
    )
    
    # Título
    story.append(Paragraph("SuperTechIABrazil", title_style))
    story.append(Paragraph("Relatório Anual 2024", styles['Heading2']))
    story.append(Spacer(1, 0.5*inch))
    
    # Introdução
    story.append(Paragraph("1. Sobre a Empresa", heading_style))
    intro = """
    A SuperTechIABrazil é uma empresa brasileira de tecnologia fundada em 2020, 
    com sede localizada na cidade de São Paulo, no estado de São Paulo. A empresa 
    atua no desenvolvimento de soluções de inteligência artificial e machine learning 
    para o mercado corporativo brasileiro e internacional.
    """
    story.append(Paragraph(intro, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    # Dados Financeiros
    story.append(Paragraph("2. Desempenho Financeiro", heading_style))
    financeiro = """
    Em 2024, a empresa SuperTechIABrazil alcançou um faturamento de 10 milhões de reais, 
    representando um crescimento de 150% em relação ao ano anterior. Este resultado 
    excepcional foi impulsionado pela expansão da base de clientes e pelo lançamento 
    de novos produtos baseados em inteligência artificial generativa.
    """
    story.append(Paragraph(financeiro, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    financeiro2 = """
    O lucro líquido da empresa foi de 2,5 milhões de reais, com uma margem de lucro 
    de 25%. A empresa manteve uma estrutura de custos enxuta, investindo 30% do 
    faturamento em pesquisa e desenvolvimento de novas tecnologias.
    """
    story.append(Paragraph(financeiro2, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    # Recursos Humanos
    story.append(Paragraph("3. Equipe e Recursos Humanos", heading_style))
    rh = """
    A SuperTechIABrazil conta atualmente com 150 funcionários, sendo 80 engenheiros 
    de software, 30 cientistas de dados, 20 profissionais de vendas e marketing, 
    e 20 colaboradores nas áreas administrativas e de suporte. A empresa tem um 
    forte compromisso com a diversidade, com 45% de mulheres em posições técnicas.
    """
    story.append(Paragraph(rh, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    rh2 = """
    O salário médio dos funcionários é de R$ 12.000,00 mensais, acima da média 
    do mercado de tecnologia brasileiro. A empresa oferece benefícios como plano 
    de saúde, vale-refeição, vale-transporte, e um programa de stock options para 
    todos os colaboradores.
    """
    story.append(Paragraph(rh2, styles['Justify']))
    story.append(Spacer(1, 0.3*inch))
    
    # Produtos e Serviços
    story.append(Paragraph("4. Produtos e Serviços", heading_style))
    produtos = """
    A empresa oferece três principais linhas de produtos: SuperAI Analytics, uma 
    plataforma de análise preditiva; SuperAI Chatbot, um sistema de atendimento 
    automatizado; e SuperAI Vision, uma solução de visão computacional para 
    controle de qualidade industrial.
    """
    story.append(Paragraph(produtos, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    produtos2 = """
    O SuperAI Analytics é o produto mais vendido, representando 60% do faturamento 
    total. A plataforma é utilizada por mais de 200 empresas clientes em diversos 
    setores, incluindo varejo, finanças, saúde e manufatura.
    """
    story.append(Paragraph(produtos2, styles['Justify']))
    story.append(PageBreak())
    
    # Clientes
    story.append(Paragraph("5. Base de Clientes", heading_style))
    clientes = """
    A SuperTechIABrazil atende 250 clientes corporativos, incluindo 15 empresas 
    listadas na B3 (Bolsa de Valores brasileira). Os principais clientes estão 
    nos setores de varejo (35%), finanças (25%), manufatura (20%), saúde (10%) 
    e outros setores (10%).
    """
    story.append(Paragraph(clientes, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    clientes2 = """
    A taxa de retenção de clientes é de 92%, uma das mais altas do setor de 
    tecnologia B2B no Brasil. O ticket médio anual por cliente é de R$ 40.000,00, 
    com contratos que variam de 12 a 36 meses de duração.
    """
    story.append(Paragraph(clientes2, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    # Tecnologia
    story.append(Paragraph("6. Infraestrutura Tecnológica", heading_style))
    tech = """
    A infraestrutura da SuperTechIABrazil é baseada em cloud computing, utilizando 
    principalmente AWS (Amazon Web Services) e Google Cloud Platform. A empresa 
    processa em média 5 terabytes de dados por mês e executa mais de 100 milhões 
    de inferências de modelos de IA mensalmente.
    """
    story.append(Paragraph(tech, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    tech2 = """
    A stack tecnológica inclui Python como linguagem principal, frameworks como 
    TensorFlow e PyTorch para machine learning, e PostgreSQL como banco de dados 
    principal. A empresa também utiliza tecnologias de containerização como Docker 
    e Kubernetes para orquestração de serviços.
    """
    story.append(Paragraph(tech2, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    # Investimentos
    story.append(Paragraph("7. Investimentos e Captação", heading_style))
    invest = """
    Em 2023, a SuperTechIABrazil recebeu um aporte de R$ 15 milhões em uma rodada 
    Série A liderada por fundos de venture capital brasileiros e internacionais. 
    Os recursos foram utilizados para expansão da equipe, desenvolvimento de novos 
    produtos e expansão comercial.
    """
    story.append(Paragraph(invest, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    invest2 = """
    A empresa planeja uma rodada Série B para 2025, com o objetivo de captar 
    R$ 50 milhões para expansão internacional, com foco inicial no mercado 
    latino-americano, especialmente México, Argentina e Chile.
    """
    story.append(Paragraph(invest2, styles['Justify']))
    story.append(Spacer(1, 0.3*inch))
    
    # Responsabilidade Social
    story.append(Paragraph("8. Responsabilidade Social e Ambiental", heading_style))
    social = """
    A SuperTechIABrazil mantém um programa de responsabilidade social que inclui 
    parcerias com 10 ONGs brasileiras focadas em educação tecnológica. A empresa 
    doa 2% do lucro líquido anual para projetos sociais e oferece 500 bolsas de 
    estudo anuais para cursos de programação e ciência de dados.
    """
    story.append(Paragraph(social, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    social2 = """
    Em termos ambientais, a empresa é carbono neutro desde 2022, compensando 100% 
    das emissões através de projetos de reflorestamento na Amazônia. Os escritórios 
    utilizam 80% de energia renovável e a empresa tem uma política de zero papel.
    """
    story.append(Paragraph(social2, styles['Justify']))
    story.append(PageBreak())
    
    # Perspectivas Futuras
    story.append(Paragraph("9. Perspectivas para 2025", heading_style))
    futuro = """
    Para 2025, a SuperTechIABrazil projeta um faturamento de R$ 25 milhões, 
    representando um crescimento de 150% em relação a 2024. A empresa planeja 
    expandir a equipe para 300 funcionários e lançar dois novos produtos focados 
    em IA generativa e automação de processos.
    """
    story.append(Paragraph(futuro, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    futuro2 = """
    A estratégia de expansão internacional prevê a abertura de escritórios em 
    três países da América Latina até o final de 2025. A empresa também planeja 
    estabelecer parcerias estratégicas com grandes players globais de tecnologia 
    para distribuição de seus produtos.
    """
    story.append(Paragraph(futuro2, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    # Conclusão
    story.append(Paragraph("10. Conclusão", heading_style))
    conclusao = """
    A SuperTechIABrazil consolidou-se como uma das principais empresas de 
    inteligência artificial do Brasil em 2024. Com um faturamento de 10 milhões 
    de reais, uma equipe de 150 profissionais altamente qualificados, e uma base 
    de 250 clientes corporativos, a empresa está bem posicionada para continuar 
    seu crescimento acelerado nos próximos anos.
    """
    story.append(Paragraph(conclusao, styles['Justify']))
    story.append(Spacer(1, 0.2*inch))
    
    conclusao2 = """
    Os investimentos em pesquisa e desenvolvimento, o compromisso com a 
    responsabilidade social e ambiental, e a visão de expansão internacional 
    demonstram a maturidade e o potencial de longo prazo da SuperTechIABrazil 
    no competitivo mercado de tecnologia.
    """
    story.append(Paragraph(conclusao2, styles['Justify']))
    story.append(Spacer(1, 0.5*inch))
    
    # Rodapé
    footer = f"""
    <para align=center>
    <i>Relatório gerado em {datetime.now().strftime('%d/%m/%Y')}</i><br/>
    <i>SuperTechIABrazil - Transformando o futuro com Inteligência Artificial</i>
    </para>
    """
    story.append(Paragraph(footer, styles['Normal']))
    
    # Gerar PDF
    doc.build(story)
    print("✅ PDF criado com sucesso: document.pdf")


if __name__ == "__main__":
    try:
        create_sample_pdf()
    except ImportError:
        print("❌ Erro: reportlab não está instalado")
        print("💡 Execute: pip install reportlab")
    except Exception as e:
        print(f"❌ Erro ao criar PDF: {e}")
        import traceback
        traceback.print_exc()
