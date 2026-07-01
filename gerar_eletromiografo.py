# -*- coding: utf-8 -*-
"""
Gera a apresentacao 'Eletromiografo (EMG)' para a disciplina
Principios de Instrumentos Biomedicos - Turma PN.
Layout limpo/neutro, 2 estudos de caso, funcionamento tecnico,
marcadores de imagem com sugestoes de busca.
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

# ---------------------------------------------------------------- paleta neutra
DARK   = RGBColor(0x22, 0x2B, 0x35)   # titulo / texto forte
GRAY   = RGBColor(0x44, 0x4B, 0x54)   # corpo
ACCENT = RGBColor(0x2F, 0x6F, 0x7A)   # detalhe teal discreto
LIGHT  = RGBColor(0x8A, 0x93, 0x9C)   # legendas / [imagem]
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
RULE   = RGBColor(0xD7, 0xDC, 0xE1)   # linha fina

prs = Presentation()
prs.slide_width  = Inches(13.333)   # 16:9
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

SW, SH = prs.slide_width, prs.slide_height


def add_slide():
    return prs.slides.add_slide(BLANK)


def textbox(slide, l, t, w, h):
    tb = slide.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    return tb, tf


def set_run(run, text, size, color, bold=False, italic=False):
    run.text = text
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = "Calibri"


def accent_bar(slide):
    """fina barra de acento no topo - identidade neutra."""
    bar = slide.shapes.add_shape(1, 0, 0, SW, Inches(0.12))
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()


def title_only(slide, title):
    accent_bar(slide)
    tb, tf = textbox(slide, Inches(0.7), Inches(0.45), Inches(12), Inches(1.0))
    p = tf.paragraphs[0]
    set_run(p.add_run(), title, 30, DARK, bold=True)
    # linha fina sob o titulo
    ln = slide.shapes.add_shape(1, Inches(0.72), Inches(1.45), Inches(11.9), Pt(2))
    ln.fill.solid(); ln.fill.fore_color.rgb = RULE; ln.line.fill.background()


def content_slide(title, bullets, img_note=None):
    """bullets: lista de (texto, nivel) ; nivel 0/1."""
    s = add_slide()
    title_only(s, title)
    tb, tf = textbox(s, Inches(0.75), Inches(1.7), Inches(11.8), Inches(5.2))
    first = True
    for item in bullets:
        text, lvl = item if isinstance(item, tuple) else (item, 0)
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.level = lvl
        p.space_after = Pt(8)
        bullet = "•  " if lvl == 0 else "–  "
        set_run(p.add_run(), bullet + text, 20 if lvl == 0 else 17,
                GRAY if lvl else DARK, bold=(lvl == 0 and text.endswith(":")))
        if lvl == 1:
            p.runs[0].font.color.rgb = GRAY
    if img_note:
        nb, nf = textbox(s, Inches(0.75), Inches(6.85), Inches(11.8), Inches(0.5))
        set_run(nf.paragraphs[0].add_run(), img_note, 12, LIGHT, italic=True)
    return s


def two_col_slide(title, left_head, left_items, right_head, right_items, img_note=None):
    s = add_slide()
    title_only(s, title)
    cols = [(Inches(0.75), left_head, left_items),
            (Inches(7.0), right_head, right_items)]
    for left, head, items in cols:
        tb, tf = textbox(s, left, Inches(1.75), Inches(5.8), Inches(5.0))
        p = tf.paragraphs[0]
        set_run(p.add_run(), head, 21, ACCENT, bold=True)
        p.space_after = Pt(10)
        for it in items:
            pp = tf.add_paragraph()
            pp.space_after = Pt(7)
            set_run(pp.add_run(), "•  " + it, 16, GRAY)
    if img_note:
        nb, nf = textbox(s, Inches(0.75), Inches(6.85), Inches(11.8), Inches(0.5))
        set_run(nf.paragraphs[0].add_run(), img_note, 12, LIGHT, italic=True)
    return s


def section_or_cover(title, subtitle=None, author=None, cover=False):
    s = add_slide()
    accent_bar(s)
    tb, tf = textbox(s, Inches(1.0), Inches(2.6), Inches(11.3), Inches(2.2))
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    set_run(p.add_run(), title, 44 if cover else 36, DARK, bold=True)
    if subtitle:
        p2 = tf.add_paragraph()
        p2.space_before = Pt(12)
        set_run(p2.add_run(), subtitle, 20, ACCENT)
    if author:
        ab, af = textbox(s, Inches(1.0), Inches(6.6), Inches(11.3), Inches(0.6))
        set_run(af.paragraphs[0].add_run(), author, 16, LIGHT)
    return s


# ============================================================ SLIDES
AUTOR = "Mikael Nereu"   # ajuste se necessario
RODAPE = "Princípios de Instrumentos Biomédicos — Turma PN"

# 1. Capa
section_or_cover("ELETROMIÓGRAFO (EMG)",
                 subtitle=RODAPE, author=AUTOR, cover=True)

# 2. Contextualizacao - pergunta de partida
content_slide("Contextualização", [
    ('"Você já parou para pensar como o cérebro “conversa” com os músculos '
     '— e como podemos escutar essa conversa?"', 0),
    ("Todo movimento voluntário começa com um sinal elétrico.", 0),
    ("Antes de medir esse sinal, precisamos entender de onde ele vem.", 0),
], "[imagem: silhueta humana com músculo/nervo destacado]")

# 3. Como o musculo se contrai
content_slide("Contextualização — como o músculo se contrai", [
    ("O cérebro envia o comando pelo neurônio motor (motoneurônio).", 0),
    ("Na junção neuromuscular há liberação de acetilcolina.", 0),
    ("A membrana da fibra muscular despolariza → surge um potencial de ação.", 0),
    ("O potencial percorre a fibra e provoca a contração muscular.", 0),
    ("Unidade Motora = 1 motoneurônio + todas as fibras que ele inerva.", 0),
], "[imagem: esquema motoneurônio → junção neuromuscular → fibra muscular]")

# 4. O sinal eletrico do musculo
content_slide("Contextualização — o sinal elétrico do músculo", [
    ("Cada contração gera potenciais de ação de unidade motora (MUAP).", 0),
    ("A soma desses potenciais pode ser captada na pele ou dentro do músculo.", 0),
    ("Características do sinal EMG:", 0),
    ("Amplitude: ~ 0,05 a 5 mV (microvolts a poucos milivolts)", 1),
    ("Frequência: ~ 10 a 500 Hz (EMG de superfície)", 1),
    ("É um sinal muito pequeno → precisa ser amplificado e filtrado.", 0),
], "[imagem: traçado de sinal EMG bruto no tempo]")

# 5. Eletromiografia (o exame)
content_slide("Eletromiografia (o exame)", [
    ("EMG: registro e análise da atividade elétrica dos músculos.", 0),
    ("Permite avaliar se o problema está no músculo, no nervo ou na "
     "junção neuromuscular.", 0),
    ("Investiga: fraqueza, fadiga, dormência, formigamento, atrofia e dor.", 0),
    ("Associada ao estudo de condução nervosa → Eletroneuromiografia (ENMG).", 0),
], "[imagem: paciente realizando exame de EMG]")

# 6. O eletromiografo (aparelho)
content_slide("O Eletromiógrafo (o aparelho)", [
    ("Capta, amplifica, filtra e registra o sinal elétrico muscular.", 0),
    ("Saídas: visual (traçado na tela) e sonora (alto-falante — o som do músculo).", 0),
    ("Unidades: amplitude em mV/µV; tempo em ms.", 0),
    ("Principais aplicações:", 0),
    ("Diagnóstico de doenças neuromusculares", 1),
    ("Reabilitação e biofeedback", 1),
    ("Controle de próteses mioelétricas", 1),
    ("Pesquisa biomecânica/esportiva e ergonomia", 1),
], "[imagem: eletromiógrafo clínico com tela]")

# 7. Historico
content_slide("Histórico / Evolução", [
    ("1791 — Luigi Galvani: “eletricidade animal” (contração da perna de rã).", 0),
    ("1849 — Du Bois-Reymond: detecção do sinal elétrico em músculo humano voluntário.", 0),
    ("1922 — Gasser & Erlanger: osciloscópio para visualizar o sinal (Prêmio Nobel).", 0),
    ("1929 — Adrian & Bronk: eletrodo de agulha concêntrica (EMG intramuscular).", 0),
    ("Anos 1960+: eletromiógrafos eletrônicos clínicos.", 0),
    ("Atualidade: aparelhos digitais, EMG de superfície sem fio, próteses por EMG.", 0),
], "[imagem: linha do tempo horizontal, estilo timeline]")

# 8. Tipos de captacao (duas colunas)
two_col_slide("Tipos de captação (eletrodos)",
    "EMG de superfície (não invasivo)",
    ["Eletrodos colados na pele (Ag/AgCl)",
     "Indolor, sem agulha",
     "Reabilitação, biofeedback, próteses, esporte",
     "Capta vários músculos juntos (menos específico)"],
    "EMG de agulha (intramuscular)",
    ["Eletrodo de agulha inserido no músculo",
     "Mais preciso — avalia fibras individuais",
     "Diagnóstico clínico (ENMG)",
     "Leve desconforto (invasivo)"],
    "[imagem: eletrodo de superfície x agulha concêntrica]")

# 9. Principio de funcionamento (mais tecnico)
content_slide("Princípio de funcionamento", [
    ("O eletrodo capta a diferença de potencial gerada pelo músculo (bioeletricidade).", 0),
    ("Sinal fraco (µV–mV) e misturado a ruído: rede de 60 Hz, ECG, outros músculos.", 0),
    ("Amplificador de instrumentação diferencial:", 0),
    ("Ganho típico de 1.000 a 10.000 (60–80 dB)", 1),
    ("Alto CMRR (> 90 dB) → rejeita o ruído comum às duas entradas", 1),
    ("Alta impedância de entrada (> 10 MΩ) p/ casar com a impedância do eletrodo", 1),
    ("Filtragem (passa-faixa) + filtro notch:", 0),
    ("Passa-faixa ~ 10–500 Hz (superfície); até ~10 kHz na agulha", 1),
    ("Notch em 60 Hz para a interferência da rede elétrica", 1),
    ("Conversão A/D: amostragem ≥ 1–2 kHz (Nyquist) → processamento → tela + som.", 0),
], "[imagem: diagrama de blocos eletrodo → amplificador → filtro → A/D → tela/som]")

# 10. Componentes
content_slide("Componentes", [
    ("1 — Eletrodos (superfície ou agulha): captação do sinal", 0),
    ("2 — Amplificador de instrumentação (alto CMRR e alta impedância)", 0),
    ("3 — Filtros (passa-faixa ~10–500 Hz; notch 60 Hz)", 0),
    ("4 — Conversor analógico-digital (A/D)", 0),
    ("5 — Processador / software de análise", 0),
    ("6 — Tela / monitor (traçado) e alto-falante (sinal sonoro)", 0),
], "[imagem: foto do aparelho com numeração apontando as partes]")

# 11. Video
section_or_cover("Vídeo — captação do sinal EMG",
                 subtitle="[inserir link do YouTube — 1 a 2 min]")

# 12. Doenca associada 1
content_slide("Condição associada (1) — Miastenia Gravis", [
    ("Doença autoimune da junção neuromuscular.", 0),
    ("Anticorpos bloqueiam os receptores de acetilcolina.", 0),
    ("Sintoma típico: fraqueza que piora com o esforço e melhora com repouso.", 0),
    ("No EMG (estimulação repetitiva): decremento progressivo da resposta.", 0),
], "[imagem: esquema da junção neuromuscular com bloqueio de receptores]")

# 13. Doenca associada 2
content_slide("Condições associadas (2)", [
    ("ELA (Esclerose Lateral Amiotrófica): degeneração dos motoneurônios.", 0),
    ("Distrofias musculares: doença da própria fibra muscular.", 0),
    ("Síndrome do túnel do carpo: compressão do nervo mediano no punho (muito comum).", 0),
    ("O EMG/ENMG ajuda a localizar a lesão: nervo × músculo × junção.", 0),
], "[imagem: comparativo nervo normal × nervo comprimido]")

# 14. Estudo de caso 01
content_slide("Estudo de Caso 01", [
    ("Mulher, 30 anos. Queixa de queda das pálpebras e visão dupla no fim do dia.", 0),
    ("Refere fraqueza nos braços que piora com o uso e melhora ao descansar.", 0),
    ("Conduta: EMG com estimulação nervosa repetitiva.", 0),
    ("Achado: decremento da resposta muscular às estimulações.", 0),
    ("Diagnóstico: Miastenia Gravis.", 0),
], "[imagem: traçado EMG mostrando decremento]")

# 15. Estudo de caso 02
content_slide("Estudo de Caso 02", [
    ("Homem, 45 anos, digitador. Formigamento e dormência nos 3 primeiros dedos "
     "da mão direita.", 0),
    ("Sintomas pioram à noite, com perda de força para “pinçar”.", 0),
    ("Conduta: eletroneuromiografia (condução nervosa + EMG de agulha).", 0),
    ("Achado: redução da velocidade de condução do nervo mediano no punho.", 0),
    ("Diagnóstico: Síndrome do Túnel do Carpo.", 0),
], "[imagem: anatomia do túnel do carpo / nervo mediano]")

# 16. Aplicacao em destaque
content_slide("Aplicação em destaque — Próteses mioelétricas", [
    ("O sinal EMG de superfície dos músculos do coto é captado por eletrodos.", 0),
    ("Esse sinal é processado e convertido em comandos para a prótese.", 0),
    ("Permite movimentos como abrir/fechar a mão a partir da intenção muscular.", 0),
    ("Une instrumentação biomédica, eletrônica e reabilitação.", 0),
], "[imagem: prótese de mão mioelétrica em uso]")

# 17. Referencias
content_slide("Referências", [
    ("WEBSTER, J. G. Medical Instrumentation: Application and Design. Wiley. (a confirmar edição)", 0),
    ("KANDEL, E. et al. Princípios de Neurociências. (base de fisiologia do potencial de ação)", 0),
    ("[adicionar fontes online confiáveis sobre EMG/eletroneuromiografia, com data de acesso]", 0),
    ("Formatar todas em ABNT, como no trabalho de referência da turma.", 0),
])

# 18. Encerramento
section_or_cover("OBRIGADO(A)!", subtitle=RODAPE, author=AUTOR)

# ---------------------------------------------------------------- salvar
OUT = r"C:\Users\Administrador\Documents\FACULDADE\PRINCÍPIOS DE INSTRUMENTOS BIOMÉDICOS - ELET0093\Eletromiografo - EMG.pptx"
prs.save(OUT)
print("Slides gerados:", len(prs.slides._sldIdLst))
print("Arquivo:", OUT)
