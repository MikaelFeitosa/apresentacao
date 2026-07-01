# -*- coding: utf-8 -*-
"""
Aula personalizada (TDAH-friendly) sobre Eletromiografia.
Conteudo gerado pelo NotebookLM a partir das fontes do usuario e
compilado aqui em PDF com layout em 'cards', falas destacadas e pausas.
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, HRFlowable, ListFlowable, ListItem,
                                KeepTogether, PageBreak)
from reportlab.lib.enums import TA_CENTER, TA_LEFT

BASE = r"C:\Users\Administrador\Documents\FACULDADE\PRINCÍPIOS DE INSTRUMENTOS BIOMÉDICOS - ELET0093"
OUT = os.path.join(BASE, "Aula Personalizada - EMG (TDAH).pdf")

# paleta
DARK = colors.HexColor("#22283a")
ACCENT = colors.HexColor("#2f6f7a")
ORANGE = colors.HexColor("#c9832f")
GREEN = colors.HexColor("#2e7d5b")
RED = colors.HexColor("#b5424a")
LGRAY = colors.HexColor("#f0f2f4")
FALA_BG = colors.HexColor("#eef5f6")
PAUSE_BG = colors.HexColor("#fbf2e3")
GRAYTX = colors.HexColor("#444b54")

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=styles["Title"], textColor=DARK, fontSize=26, leading=30)
SUB = ParagraphStyle("SUB", parent=styles["Normal"], textColor=ACCENT, fontSize=13,
                     alignment=TA_CENTER, leading=18)
MOD = ParagraphStyle("MOD", parent=styles["Heading2"], textColor=colors.white, fontSize=15,
                     leading=19, spaceBefore=0, spaceAfter=0)
LABEL = ParagraphStyle("LABEL", parent=styles["Normal"], textColor=colors.white, fontSize=9,
                       fontName="Helvetica-Bold", leading=11)
BODY = ParagraphStyle("BODY", parent=styles["Normal"], textColor=GRAYTX, fontSize=10.5, leading=15)
BODY_I = ParagraphStyle("BODY_I", parent=BODY, fontName="Helvetica-Oblique")
FALA = ParagraphStyle("FALA", parent=styles["Normal"], textColor=DARK, fontSize=11,
                      leading=16, fontName="Helvetica-Oblique")
NOTE = ParagraphStyle("NOTE", parent=styles["Normal"], textColor=GRAYTX, fontSize=9.5, leading=13)


def pill(text, bg):
    t = Table([[Paragraph(text, LABEL)]], colWidths=[38 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("ROUNDEDCORNERS", [4, 4, 4, 4]),
    ]))
    return t


def module_card(num, title, analogia, ideias, fala, autoteste):
    els = []
    # header bar
    hdr = Table([[Paragraph(f"Módulo {num} &nbsp;&nbsp; {title}", MOD)]], colWidths=[170 * mm])
    hdr.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ACCENT),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    els.append(hdr)
    els.append(Spacer(1, 5))

    # analogia
    els.append(pill("ANALOGIA", ORANGE))
    els.append(Spacer(1, 3))
    els.append(Paragraph(analogia, BODY_I))
    els.append(Spacer(1, 7))

    # ideia principal
    els.append(pill("IDEIA PRINCIPAL", ACCENT))
    els.append(Spacer(1, 3))
    items = [ListItem(Paragraph(i, BODY), leftIndent=6) for i in ideias]
    els.append(ListFlowable(items, bulletType="bullet", start="•",
                            bulletColor=ACCENT, leftIndent=12))
    els.append(Spacer(1, 7))

    # fala (highlighted box)
    fala_tbl = Table([[Paragraph("<b>FALA (o que dizer ao apresentar):</b><br/><br/>" + fala, FALA)]],
                     colWidths=[170 * mm])
    fala_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), FALA_BG),
        ("LINEBEFORE", (0, 0), (0, -1), 3, ACCENT),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    els.append(fala_tbl)
    els.append(Spacer(1, 6))

    # pausa + autoteste
    pausa_tbl = Table([[Paragraph("<b>&#9208; PAUSA — respire e responda de cabeça:</b><br/>" + autoteste, NOTE)]],
                      colWidths=[170 * mm])
    pausa_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PAUSE_BG),
        ("LINEBEFORE", (0, 0), (0, -1), 3, ORANGE),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    els.append(pausa_tbl)
    return KeepTogether(els)


# ---------------------------------------------------------------- CONTEÚDO
modules = [
    dict(
        num=1, title='O músculo "dá choque" e a unidade motora',
        analogia='Imagine o grupo de WhatsApp da sua equipe. O <b>neurônio motor</b> é o '
                 'chefe (o admin do grupo), e as <b>fibras musculares</b> são os funcionários. '
                 'O chefe manda UMA mensagem e todos os funcionários daquele grupo começam a '
                 'trabalhar ao mesmo tempo.',
        ideias=[
            'O sinal de EMG é a eletricidade gerada quando o músculo se contrai.',
            'Essa eletricidade nasce de um fluxo de íons atravessando a membrana das fibras.',
            'A <b>unidade motora</b> é a peça mais básica do músculo: um neurônio + o grupo de '
            'fibras que ele comanda.',
            'A ativação contínua dessas unidades gera pulsos que se somam e formam o sinal EMG.',
        ],
        fala='"Para o músculo se mover, ele precisa de um comando elétrico. Isso acontece na '
             'chamada unidade motora, que é um neurônio e as fibras musculares que ele controla. '
             'Quando o neurônio dispara, um fluxo de íons cruza as fibras e gera uma corrente '
             'elétrica que podemos captar e medir!"',
        autoteste='O que compõe uma unidade motora? &nbsp; <i>(Resposta: um neurônio motor + o '
                  'grupo de fibras musculares que ele inerva.)</i>',
    ),
    dict(
        num=2, title='Adrian, Bronk e a agulha "mágica" (1928–1929)',
        analogia='Imagine tentar ouvir UMA pessoa falando no meio de um estádio lotado — '
                 'impossível! Adrian e Bronk inventaram um "microfone ultra-direcional" (o '
                 'eletrodo de agulha) para ouvir só um pequeno grupo de fibras, sem precisar '
                 '"quebrar o teto do estádio" (ou seja, sem cirurgia).',
        ideias=[
            'Entre 1928 e 1929, Edgar Adrian e Detlev Bronk publicaram estudos revolucionários.',
            'Inventaram o <b>eletrodo de agulha concêntrica</b>: um fio de cobre fininho dentro '
            'de uma agulha de aço.',
            'Antes, era preciso fazer cirurgia dissecando os nervos de animais anestesiados.',
            'Com a agulha, dava para espetar o músculo intacto de humanos durante o movimento.',
            'Sacada: como o músculo responde a cada impulso do nervo, gravar o músculo mede '
            'exatamente a atividade do nervo — sem cirurgia.',
        ],
        fala='"Em 1929, Adrian e Bronk mudaram a história ao inventar o eletrodo de agulha '
             'concêntrica: um fio de cobre dentro de uma agulha de aço. Eles provaram que, '
             'espetando essa agulha num músculo intacto, dava para ler os sinais do nervo sem '
             'cirurgias. Isso abriu as portas para exames de movimento em humanos vivos!"',
        autoteste='Como o eletrodo de agulha mudou o estudo do sinal? &nbsp; <i>(Resposta: '
                  'permitiu medir a atividade do nervo direto no músculo intacto, durante o '
                  'movimento, sem dissecar nervos.)</i>',
    ),
    dict(
        num=3, title='A jornada do sinal — da pele para a tela',
        analogia='Pense num show de rock. O <b>eletrodo</b> é o microfone captando a voz '
                 'fraquinha. O <b>pré-amplificador</b> é o técnico de som que usa um truque '
                 '(CMRR) para rejeitar o chiado de todo lado. Os <b>filtros</b> são os seguranças '
                 'da porta: o passa-alta barra a galera lenta demais, o passa-baixa barra os '
                 'acelerados demais. O <b>conversor A/D</b> é o gravador que tira milhares de '
                 '"fotos" do som por segundo.',
        ideias=[
            'Eletrodos captam o sinal muito fraco na pele (só 0–6 mV).',
            'O pré-amplificador dá o 1º empurrão (ganho baixo de 11,4 p/ não distorcer) e usa o '
            'CMRR para rejeitar ruído comum. Ganho total do circuito ≈ 2900×.',
            'Filtro passa-alta (corte em <b>20 Hz</b>): tira ruído lento (balanço do cabo, '
            'movimento da pele).',
            'Filtro passa-baixa (corte em <b>500 Hz</b>): tira ruído de alta frequência.',
            'O conversor A/D digitaliza a <b>2000 amostras por segundo</b> (2000 Hz).',
        ],
        fala='"O eletromiógrafo pega um sinal minúsculo e o transforma em dados de computador. '
             'Começa com um pré-amplificador que barra ruídos comuns; depois passa por dois '
             '\'seguranças\': um filtro passa-alta de 20 Hz e um passa-baixa de 500 Hz. Por fim, '
             'converte tudo digitalmente a 2000 amostras por segundo, com ganho total de 2900×!"',
        autoteste='Quais são os cortes exatos dos filtros? &nbsp; <i>(Resposta: 20 Hz no '
                  'passa-alta e 500 Hz no passa-baixa.)</i>',
    ),
    dict(
        num=4, title='Por que o "filtro notch" é o vilão?',
        analogia='Você quer apagar a buzina chata de uma gravação — mas a buzina tem exatamente '
                 'a mesma nota da voz do seu cantor favorito. Se você "passa a tesoura" naquela '
                 'nota (filtro notch), a voz do cantor some junto e estraga a música.',
        ideias=[
            'A rede elétrica joga um ruído constante de 50 Hz (ou 60 Hz) nos equipamentos.',
            'A solução fácil seria um "filtro notch" cortando exatamente essa frequência.',
            'Mas no EMG isso <b>NÃO</b> é recomendado!',
            'A energia mais rica do sinal muscular está bem na faixa de <b>30 a 150 Hz</b>.',
            'Cortar os 50 Hz destrói informação vital do músculo — e nem tira toda a distorção. '
            'O ideal é usar <b>filtros adaptativos</b>.',
        ],
        fala='"A tomada da parede gera um ruído de 50 Hz. Muita gente usa o famoso \'filtro '
             'notch\' para cortar essa frequência, mas no EMG isso é um desastre! A energia mais '
             'importante do músculo vive entre 30 e 150 Hz. Se você usa o notch, destrói dados '
             'vitais do músculo junto com o ruído."',
        autoteste='Onde fica a maior energia útil do EMG e por que o notch atrapalha? &nbsp; '
                  '<i>(Resposta: entre 30 e 150 Hz; o notch de 50/60 Hz apagaria sinal útil que '
                  'está bem no meio dessa faixa.)</i>',
    ),
    dict(
        num=5, title='Mão robótica — a mente controlando a máquina',
        analogia='É como um controle de videogame — só que, em vez de apertar botões com os '
                 'dedos, você usa a própria eletricidade do seu braço para mandar comandos de '
                 '"apertar" ou "levantar" para um robô.',
        ideias=[
            'O grande objetivo de projetar esse circuito é reabilitação e próteses.',
            'O maior desafio era fazer um circuito de amplificação e filtragem MUITO pequeno.',
            'Ele precisa caber dentro de uma mão robótica, com espaço ultralimitado.',
            'Com o circuito embutido, a prótese lê a eletricidade do braço e se move sozinha.',
            'Foi testado comandando movimentos reais: flexão de antebraço e apertar uma bola '
            '(preensão esférica).',
        ],
        fala='"Toda essa engenharia de filtros e ganhos serve para algo de ficção científica: '
             'controlar próteses! O objetivo era um circuito pequeno o bastante para caber dentro '
             'de uma mão robótica. Assim, a intenção de apertar uma bola gera sinais que comandam '
             'os motores da prótese na hora!"',
        autoteste='Qual era a principal restrição física do circuito? &nbsp; <i>(Resposta: ser '
                  'pequeno o suficiente para caber no espaço limitado de uma mão robótica.)</i>',
    ),
]

# ---------------------------------------------------------------- BUILD
doc = SimpleDocTemplate(OUT, pagesize=A4, topMargin=18 * mm, bottomMargin=16 * mm,
                        leftMargin=20 * mm, rightMargin=20 * mm,
                        title="Aula Personalizada - EMG")

story = []
# capa
story.append(Spacer(1, 40 * mm))
story.append(Paragraph("Aula Personalizada", H1))
story.append(Spacer(1, 4))
story.append(Paragraph("Eletromiografia (EMG) — versão anti-preguiça, feita para foco", SUB))
story.append(Spacer(1, 10 * mm))
story.append(HRFlowable(width="60%", thickness=1.2, color=ACCENT, hAlign="CENTER"))
story.append(Spacer(1, 8 * mm))
como_usar = (
    "<b>Como usar este material:</b><br/>"
    "• São 5 módulos curtos. Faça UM de cada vez — não precisa ler tudo de uma vez.<br/>"
    "• Em cada módulo: primeiro a <b>analogia</b> (para entender), depois a <b>ideia</b>, "
    "depois a <b>fala</b> pronta para a apresentação.<br/>"
    "• No fim de cada módulo há uma <b>PAUSA</b>: pare, respire e responda a pergunta de cabeça. "
    "Se acertar, siga. Se não, releia só a fala.<br/>"
    "• Meta realista: 1 módulo agora. Depois um intervalo. Volte quando quiser."
)
box = Table([[Paragraph(como_usar, BODY)]], colWidths=[170 * mm])
box.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), LGRAY),
    ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ("TOPPADDING", (0, 0), (-1, -1), 10), ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
]))
story.append(box)
story.append(PageBreak())

for m in modules:
    story.append(module_card(**m))
    story.append(Spacer(1, 9))

# fechamento
story.append(Spacer(1, 4))
story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#d7dce1")))
story.append(Spacer(1, 6))
fim = (
    "<b>Fechou os 5 módulos? Você já sabe apresentar.</b> "
    "Para a apresentação, a espinha dorsal é: (1) o músculo gera eletricidade na unidade motora → "
    "(2) Adrian & Bronk criaram a agulha para captar isso → (3) o eletromiógrafo amplifica e "
    "filtra o sinal → (4) cuidado com o notch → (5) isso serve até para mover próteses. "
    "Se travar, é só ler a caixa <b>FALA</b> de cada módulo, na ordem."
)
story.append(Paragraph(fim, BODY))


def footer(canvas, d):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#9aa2ab"))
    canvas.drawCentredString(A4[0] / 2, 10 * mm,
                             "Aula Personalizada — EMG  |  Princípios de Instrumentos Biomédicos — Turma PN")
    canvas.restoreState()


doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("PDF gerado:", OUT)
