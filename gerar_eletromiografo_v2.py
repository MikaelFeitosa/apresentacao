# -*- coding: utf-8 -*-
"""
Apresentacao 'Eletromiografo (EMG)' - versao 2, com imagens/graficos embutidos.
Layout limpo/neutro. Gera 'Eletromiografo - EMG (v2).pptx'.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

BASE = r"C:\Users\Administrador\Documents\FACULDADE\PRINCÍPIOS DE INSTRUMENTOS BIOMÉDICOS - ELET0093"
IMG = os.path.join(BASE, "img")

DARK   = RGBColor(0x22, 0x2B, 0x35)
GRAY   = RGBColor(0x44, 0x4B, 0x54)
ACCENT = RGBColor(0x2F, 0x6F, 0x7A)
LIGHT  = RGBColor(0x8A, 0x93, 0x9C)
RULE   = RGBColor(0xD7, 0xDC, 0xE1)

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
SW, SH = prs.slide_width, prs.slide_height


def add_slide():
    return prs.slides.add_slide(BLANK)

def _tb(slide, l, t, w, h):
    tb = slide.shapes.add_textbox(l, t, w, h); tb.text_frame.word_wrap = True
    return tb, tb.text_frame

def _run(run, text, size, color, bold=False, italic=False):
    run.text = text; run.font.size = Pt(size); run.font.color.rgb = color
    run.font.bold = bold; run.font.italic = italic; run.font.name = "Calibri"

def accent_bar(slide):
    bar = slide.shapes.add_shape(1, 0, 0, SW, Inches(0.12))
    bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()

def title_only(slide, title):
    accent_bar(slide)
    _, tf = _tb(slide, Inches(0.7), Inches(0.42), Inches(12), Inches(1.0))
    _run(tf.paragraphs[0].add_run(), title, 28, DARK, bold=True)
    ln = slide.shapes.add_shape(1, Inches(0.72), Inches(1.35), Inches(11.9), Pt(2))
    ln.fill.solid(); ln.fill.fore_color.rgb = RULE; ln.line.fill.background()

def bullets_box(slide, bullets, left, top, width, height, size0=18, size1=15):
    _, tf = _tb(slide, left, top, width, height)
    first = True
    for item in bullets:
        text, lvl = item if isinstance(item, tuple) else (item, 0)
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False; p.level = lvl; p.space_after = Pt(7)
        bullet = "•  " if lvl == 0 else "–  "
        _run(p.add_run(), bullet + text, size0 if lvl == 0 else size1,
             DARK if lvl == 0 else GRAY, bold=(lvl == 0 and text.endswith(":")))

def img_note(slide, note):
    _, nf = _tb(slide, Inches(0.75), Inches(7.0), Inches(11.8), Inches(0.4))
    _run(nf.paragraphs[0].add_run(), note, 11, LIGHT, italic=True)

def pic(slide, name, left, top, width):
    path = os.path.join(IMG, name)
    return slide.shapes.add_picture(path, left, top, width=width)

def content_img(title, bullets, image=None, note=None, img_top=1.7, img_w=6.0):
    """bullets left, image right."""
    s = add_slide(); title_only(s, title)
    bullets_box(s, bullets, Inches(0.75), Inches(1.7), Inches(6.0), Inches(5.0))
    if image:
        pic(s, image, Inches(6.9), Inches(img_top), Inches(img_w))
    if note:
        img_note(s, note)
    return s

def image_full(title, image, caption=None, img_w=9.2):
    s = add_slide(); title_only(s, title)
    p = pic(s, image, Inches(0), Inches(1.7), Inches(img_w))
    # center horizontally
    p.left = int((SW - p.width) / 2)
    if caption:
        _, cf = _tb(s, Inches(1), Inches(6.6), Inches(11.3), Inches(0.6))
        cf.paragraphs[0].alignment = PP_ALIGN.CENTER
        _run(cf.paragraphs[0].add_run(), caption, 13, GRAY, italic=True)
    return s

def cover_or_section(title, subtitle=None, author=None, cover=False):
    s = add_slide(); accent_bar(s)
    _, tf = _tb(s, Inches(1.0), Inches(2.6), Inches(11.3), Inches(2.2))
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    _run(tf.paragraphs[0].add_run(), title, 44 if cover else 34, DARK, bold=True)
    if subtitle:
        p2 = tf.add_paragraph(); p2.space_before = Pt(12)
        _run(p2.add_run(), subtitle, 20, ACCENT)
    if author:
        _, af = _tb(s, Inches(1.0), Inches(6.6), Inches(11.3), Inches(0.6))
        _run(af.paragraphs[0].add_run(), author, 16, LIGHT)
    return s

# ============================================================ SLIDES
AUTOR = "Mikael Nereu"
RODAPE = "Princípios de Instrumentos Biomédicos — Turma PN"

# 1. Capa
cover_or_section("ELETROMIÓGRAFO (EMG)", subtitle=RODAPE, author=AUTOR, cover=True)

# 2. Contextualização - pergunta
content_img("Contextualização", [
    ('"Você já parou para pensar como o cérebro “conversa” com os músculos '
     '— e como podemos escutar essa conversa?"', 0),
    ("Todo movimento voluntário começa com um sinal elétrico.", 0),
    ("Antes de medir esse sinal, precisamos entender de onde ele vem.", 0),
], image="01_sinal_emg.png", img_top=2.6, img_w=6.0,
   note="[imagem opcional: foto de exame de EMG no braço]")

# 3. Como o músculo se contrai (+ unidade motora)
content_img("Como o músculo se contrai", [
    ("O cérebro envia o comando pelo motoneurônio.", 0),
    ("Na junção neuromuscular há liberação de acetilcolina.", 0),
    ("A membrana da fibra despolariza → potencial de ação.", 0),
    ("O potencial percorre a fibra e gera a contração.", 0),
    ("Unidade motora: 1 motoneurônio + todas as fibras que ele inerva.", 0),
], image="02_unidade_motora.png", img_top=2.9, img_w=6.2)

# 4. Sinal elétrico do músculo
content_img("O sinal elétrico do músculo", [
    ("Cada contração gera potenciais de ação (MUAP).", 0),
    ("A soma é captada na pele ou dentro do músculo.", 0),
    ("Amplitude: ~0,05 a 5 mV (µV a poucos mV)", 1),
    ("Frequência: ~10 a 500 Hz (superfície)", 1),
    ("Sinal muito pequeno → precisa amplificar e filtrar.", 0),
], image="01_sinal_emg.png", img_top=3.0, img_w=6.0)

# 5. Eletromiografia (o exame)
content_img("Eletromiografia (o exame)", [
    ("EMG: registro e análise da atividade elétrica dos músculos.", 0),
    ("Avalia se o problema está no músculo, no nervo ou na junção.", 0),
    ("Investiga: fraqueza, fadiga, dormência, atrofia, dor.", 0),
    ("Com o estudo de condução nervosa → Eletroneuromiografia (ENMG).", 0),
], image="07_superficie_vs_agulha.png", img_top=3.0, img_w=6.0)

# 6. O eletromiógrafo (aparelho)
content_img("O Eletromiógrafo (o aparelho)", [
    ("Capta, amplifica, filtra e registra o sinal muscular.", 0),
    ("Saídas: visual (traçado) e sonora (o som do músculo).", 0),
    ("Aplicações:", 0),
    ("Diagnóstico de doenças neuromusculares", 1),
    ("Reabilitação e biofeedback", 1),
    ("Próteses mioelétricas", 1),
    ("Pesquisa biomecânica e ergonomia", 1),
], image="05_blocos.png", img_top=3.6, img_w=6.2,
   note="[imagem opcional: foto de um eletromiógrafo clínico]")

# 7. Histórico (imagem cheia - timeline)
image_full("Histórico / Evolução", "03_linha_tempo.png",
           caption="De Ramón y Cajal (1904) ao \"size principle\" de Henneman (1957)", img_w=11.0)

# 8. Tipos de captação
content_img("Tipos de captação (eletrodos)", [
    ("EMG de superfície (não invasivo):", 0),
    ("Eletrodos na pele; indolor; reabilitação, próteses", 1),
    ("Capta vários músculos juntos (menos específico)", 1),
    ("EMG de agulha (intramuscular):", 0),
    ("Agulha no músculo; alta precisão", 1),
    ("Diagnóstico clínico (ENMG); leve desconforto", 1),
], image="07_superficie_vs_agulha.png", img_top=3.2, img_w=6.0)

# 9. Eletrodo de agulha concêntrica (imagem cheia)
image_full("Eletrodo de agulha concêntrica", "04_agulha.png",
           caption="Adrian & Bronk (1928–1929): cânula = referência, fio de cobre = registro", img_w=9.5)

# 10. Princípio de funcionamento (blocos)
image_full("Princípio de funcionamento", "05_blocos.png",
           caption="Amplificação diferencial (alto CMRR) + filtragem + conversão A/D", img_w=11.5)

# 11. Detalhe técnico do funcionamento
content_img("Funcionamento — detalhe técnico", [
    ("Amplificador de instrumentação (INA128):", 0),
    ("Ganho da 1ª etapa baixo (11,4) p/ não saturar", 1),
    ("Alto CMRR e alta impedância de entrada", 1),
    ("Ganho total do circuito ≈ 2900", 1),
    ("Filtros (Sallen-Key):", 0),
    ("Passa-alta 20 Hz (2ª ordem)", 1),
    ("Passa-baixa 500 Hz (4ª ordem)", 1),
    ("ADC: amostragem a 2000 Hz", 0),
], image="06_filtros.png", img_top=2.9, img_w=6.0)

# 12. Ruído e por que não usar notch
content_img("Ruído e filtragem", [
    ("Artefato de movimento (0–20 Hz) → passa-alta 20 Hz.", 0),
    ("Ruído de alta frequência → passa-baixa 500 Hz.", 0),
    ("Rede elétrica (50/60 Hz):", 0),
    ("NÃO usar filtro notch no EMG!", 1),
    ("Destruiria o sinal útil (30–150 Hz)", 1),
    ("Usar filtragem adaptativa", 1),
], image="08_notch.png", img_top=3.0, img_w=6.0)

# 13. Vídeo
cover_or_section("Vídeo — captação do sinal EMG",
                 subtitle="[inserir link do YouTube — 1 a 2 min]")

# 14. Doença 1 - Miastenia Gravis
content_img("Condição associada (1) — Miastenia Gravis", [
    ("Doença autoimune da junção neuromuscular.", 0),
    ("Anticorpos bloqueiam receptores de acetilcolina.", 0),
    ("Fraqueza que piora com esforço, melhora com repouso.", 0),
    ("EMG (estimulação repetitiva): decremento da resposta.", 0),
], image="02_unidade_motora.png", img_top=3.0, img_w=6.0,
   note="[imagem opcional: esquema da junção neuromuscular bloqueada]")

# 15. Doença 2 - outras
content_img("Condições associadas (2)", [
    ("ELA: degeneração dos motoneurônios.", 0),
    ("Distrofias musculares: doença da própria fibra.", 0),
    ("Síndrome do túnel do carpo: compressão do nervo mediano.", 0),
    ("O EMG/ENMG localiza a lesão: nervo × músculo × junção.", 0),
], image="04_agulha.png", img_top=3.2, img_w=6.0)

# 16. Estudo de caso 1
content_img("Estudo de Caso 01", [
    ("Mulher, 30 anos. Queda das pálpebras e visão dupla no fim do dia.", 0),
    ("Fraqueza nos braços que piora com o uso.", 0),
    ("Conduta: EMG com estimulação nervosa repetitiva.", 0),
    ("Achado: decremento da resposta muscular.", 0),
    ("Diagnóstico: Miastenia Gravis.", 0),
], image="01_sinal_emg.png", img_top=3.4, img_w=6.0)

# 17. Estudo de caso 2
content_img("Estudo de Caso 02", [
    ("Homem, 45 anos, digitador. Dormência nos 3 primeiros dedos.", 0),
    ("Piora à noite, perda de força para “pinçar”.", 0),
    ("Conduta: eletroneuromiografia.", 0),
    ("Achado: condução lenta do nervo mediano no punho.", 0),
    ("Diagnóstico: Síndrome do Túnel do Carpo.", 0),
], image="07_superficie_vs_agulha.png", img_top=3.4, img_w=6.0)

# 18. Aplicação - prótese
content_img("Aplicação — próteses mioelétricas", [
    ("O EMG de superfície do coto é captado por eletrodos.", 0),
    ("O sinal é processado e vira comando para a prótese.", 0),
    ("Permite abrir/fechar a mão pela intenção muscular.", 0),
    ("Testado com preensão esférica e flexão de antebraço.", 0),
], image="05_blocos.png", img_top=3.2, img_w=6.0,
   note="[imagem opcional: foto de prótese de mão mioelétrica]")

# 19. Referências
content_img("Referências", [
    ("Artigo do legado de Adrian & Bronk (PMC) — histórico/fisiologia.", 0),
    ("Surface EMG Signal Amplification and Filtering (IJCA) — técnica.", 0),
    ("Webster, J. G. — Medical Instrumentation (livro-texto da área).", 0),
    ("[formatar em ABNT como no trabalho de referência da turma]", 0),
], image=None)

# 20. Encerramento
cover_or_section("OBRIGADO(A)!", subtitle=RODAPE, author=AUTOR)

OUT = os.path.join(BASE, "Eletromiografo - EMG (v2).pptx")
prs.save(OUT)
print("Slides:", len(prs.slides._sldIdLst))
print("Arquivo:", OUT)
