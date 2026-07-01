# -*- coding: utf-8 -*-
"""
Guia de estudo - Eletromiografia (EMG)
Gerado a partir de conteudo extraido via NotebookLM das fontes do usuario:
  - "The neural control of movement... legacy of Adrian and Bronk" (PMC)
  - "Surface EMG Signal Amplification and Filtering" (IJCA)
Produz um PDF multi-pagina com texto + diagramas (matplotlib).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.backends.backend_pdf import PdfPages
from scipy import signal
import numpy as np

OUT = r"C:\Users\Administrador\Documents\FACULDADE\PRINCÍPIOS DE INSTRUMENTOS BIOMÉDICOS - ELET0093\Guia de Estudo - EMG.pdf"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#444444",
})

DARK = "#22283a"
ACCENT = "#2f6f7a"
GRAY = "#444b54"
LIGHT = "#e9edf0"

PAGE_W, PAGE_H = 8.27, 11.69  # A4 portrait in inches


def new_page():
    fig = plt.figure(figsize=(PAGE_W, PAGE_H))
    return fig


def header(fig, title, subtitle=None):
    # Shrink title font if it's long, so it never clips off the page edge.
    fs = 20 if len(title) <= 40 else max(14, 20 - (len(title) - 40) * 0.28)
    fig.text(0.08, 0.955, title, fontsize=fs, fontweight="bold", color=DARK)
    if subtitle:
        fig.text(0.08, 0.925, subtitle, fontsize=11, color=ACCENT)
    fig.add_artist(plt.Line2D([0.08, 0.92], [0.905, 0.905], color=LIGHT, linewidth=1.5, transform=fig.transFigure))


def body_text(fig, text, y_start=0.87, fontsize=10.3, line_h=0.023, width_chars=95):
    import textwrap
    y = y_start
    for para in text.split("\n\n"):
        wrapped = textwrap.fill(para.strip(), width_chars)
        n_lines = wrapped.count("\n") + 1
        fig.text(0.08, y, wrapped, fontsize=fontsize, color=GRAY, va="top", linespacing=1.5)
        y -= line_h * n_lines + 0.018
    return y


def footer(fig, page_num):
    fig.text(0.5, 0.02, f"Guia de Estudo — EMG  |  Princípios de Instrumentos Biomédicos — Turma PN  |  {page_num}",
              fontsize=8, color="#9aa2ab", ha="center")


pdf = PdfPages(OUT)
page_num = 1

# ============================================================ CAPA
fig = new_page()
fig.patch.set_facecolor("white")
fig.add_artist(mpatches.Rectangle((0, 0.86), 1, 0.02, transform=fig.transFigure, color=ACCENT, linewidth=0))
fig.text(0.5, 0.62, "GUIA DE ESTUDO", fontsize=16, color=ACCENT, ha="center", fontweight="bold")
fig.text(0.5, 0.55, "Eletromiografia (EMG)", fontsize=30, color=DARK, ha="center", fontweight="bold")
fig.text(0.5, 0.49, "Histórico, princípio de funcionamento e instrumentação", fontsize=13, color=GRAY, ha="center")
fig.text(0.5, 0.20,
         "Conteúdo extraído e verificado a partir de:\n"
         "• Legacy of Adrian & Bronk — motor unit recordings (PMC)\n"
         "• Surface EMG Signal Amplification and Filtering (IJCA)",
         fontsize=10.5, color=GRAY, ha="center", linespacing=2.0)
fig.text(0.5, 0.06, "Princípios de Instrumentos Biomédicos — Turma PN", fontsize=10, color="#9aa2ab", ha="center")
pdf.savefig(fig)
plt.close(fig)

# ============================================================ PAGE: Fisiologia (contexto)
fig = new_page()
header(fig, "1. Contextualização fisiológica", "De onde vem o sinal que o EMG mede")
body_text(fig,
    "Todo movimento voluntário começa com um comando elétrico do cérebro, transmitido por um "
    "neurônio motor (motoneurônio). Na junção neuromuscular, esse comando libera acetilcolina, "
    "que despolariza a membrana da fibra muscular e gera um potencial de ação — o mesmo tipo de "
    "sinal elétrico que o eletromiógrafo capta.\n\n"
    "Unidade motora: um motoneurônio e todas as fibras musculares que ele inerva. O conceito foi "
    "definido por Liddell e Sherrington em 1925, mas foram Edgar Adrian e Detlev Bronk, em "
    "1928–1929, que primeiro registraram essa atividade em humanos vivos, sem precisar dissecar "
    "o nervo — usando o eletrodo de agulha concêntrica que eles mesmos inventaram (ver seção 3).\n\n"
    "Codificação por frequência (rate coding): Adrian e Bronk mostraram que a força de uma "
    "contração depende da frequência de disparo do neurônio motor — de cerca de 5 pulsos/s em "
    "forças baixas até 50 ou mais pulsos/s em contrações fortes.\n\n"
    "Recrutamento: força maior não vem só de disparar mais rápido — o sistema nervoso também "
    "recruta progressivamente mais unidades motoras. Em 1957, Elwood Henneman formalizou o "
    "\"princípio do tamanho\" (size principle): as unidades motoras são recrutadas em ordem, das "
    "menores para as maiores.")
footer(fig, page_num); page_num += 1
pdf.savefig(fig); plt.close(fig)

# ============================================================ PAGE: Linha do tempo
fig = new_page()
header(fig, "2. Linha do tempo histórica", "Da descoberta da unidade motora à EMG clínica moderna")

events = [
    (1904, "Ramón y Cajal", "Funda a base da conectividade\ndo sistema nervoso"),
    (1921, "Sherrington", "Primeiro sistema de EMG\nde registro global"),
    (1925, "Liddell & Sherrington", "Introduzem o conceito de\n\"unidade motora\""),
    (1928, "Adrian & Bronk", "Eletrodo de agulha concêntrica;\nregistro in vivo em humanos"),
    (1932, "Nobel", "Adrian e Sherrington recebem\no Prêmio Nobel"),
    (1938, "Denny-Brown & Pennybacker", "Nasce a EMG clínica:\nfibrilação x fasciculação"),
    (1957, "Henneman", "\"Size principle\": recrutamento\nordenado das unidades motoras"),
]

ax = fig.add_axes([0.03, 0.45, 0.94, 0.4])
n_ev = len(events)
ax.set_xlim(-0.5, n_ev - 0.5)
ax.set_ylim(-1.6, 1.6)
ax.axhline(0, color=ACCENT, linewidth=2, zorder=1)
ax.axis("off")

# BUGFIX: place events at EQUALLY SPACED x positions (by index), not at
# their true year value — several years (1921-1938) are close together
# on a real timescale and their labels collided/overlapped when spaced
# proportionally to the year.
for i, (year, name, desc) in enumerate(events):
    x = i
    y_off = 1 if i % 2 == 0 else -1
    ax.plot([x, x], [0, y_off * 0.25], color=ACCENT, linewidth=1.2, zorder=2)
    ax.scatter([x], [0], color=ACCENT, s=45, zorder=3, edgecolor="white", linewidth=1)
    va = "bottom" if y_off > 0 else "top"
    ax.text(x, y_off * 0.35, f"{year}", fontsize=10, fontweight="bold", color=DARK, ha="center", va=va)
    ax.text(x, y_off * 0.9, f"{name}\n{desc}", fontsize=7.6, color=GRAY, ha="center",
            va=va, linespacing=1.3)

body_text(fig,
    "Nota: o histórico mais amplo da eletromiografia costuma citar Luigi Galvani (1791, "
    "\"eletricidade animal\") como marco anterior a esta linha do tempo; essa parte não constava "
    "nas fontes verificadas do notebook e é mantida aqui apenas como contexto geral, não como "
    "dado extraído das fontes.\n\n"
    "Legado técnico: o desenho original do eletrodo de agulha concêntrica de Adrian e Bronk "
    "continua em uso quase um século depois, e inspirou diretamente inovações posteriores como "
    "agulhas multieletrodo e arranjos de fio microfabricados. Até os algoritmos automáticos "
    "modernos de separação de sinais mioelétricos em trens de potenciais individuais se baseiam "
    "no mesmo princípio de discriminação visual de formas de onda que eles propuseram.",
    y_start=0.38)
footer(fig, page_num); page_num += 1
pdf.savefig(fig); plt.close(fig)

# ============================================================ PAGE: Eletrodo de agulha concêntrica (diagrama)
fig = new_page()
header(fig, "3. O eletrodo de agulha concêntrica", "Adrian & Bronk, 1928–1929")

ax = fig.add_axes([0.15, 0.55, 0.7, 0.3])
ax.set_xlim(0, 10)
ax.set_ylim(-2, 2)
ax.axis("off")

# outer needle (steel cannula) - reference electrode
needle = mpatches.FancyBboxPatch((1, -0.6), 7, 1.2, boxstyle="round,pad=0,rounding_size=0.05",
                                   linewidth=2, edgecolor="#7a828c", facecolor="#d8dde1")
ax.add_patch(needle)
# needle tip
tip = mpatches.Polygon([[8, -0.6], [8, 0.6], [9.3, 0]], closed=True, facecolor="#7a828c", edgecolor="#7a828c")
ax.add_patch(tip)
# inner copper wire
ax.plot([1.3, 8.6], [0, 0], color="#c9832f", linewidth=3, solid_capstyle="round")
ax.scatter([8.6], [0], color="#c9832f", s=40, zorder=5)

ax.annotate("Cânula de aço (eletrodo de referência)", xy=(4, 0.6), xytext=(2, 1.6),
            fontsize=8.5, color=GRAY, arrowprops=dict(arrowstyle="-", color="#9aa2ab"))
ax.annotate("Fio de cobre esmaltado (36 AWG, 193 μm)\n— eletrodo de registro", xy=(5, 0), xytext=(1.5, -1.8),
            fontsize=8.5, color=GRAY, arrowprops=dict(arrowstyle="-", color="#9aa2ab"))
ax.annotate("Ponta —\ninserida no músculo", xy=(8.8, 0), xytext=(8.3, 1.6),
            fontsize=8.5, color=GRAY, ha="center", arrowprops=dict(arrowstyle="-", color="#9aa2ab"))

body_text(fig,
    "Como funciona: a cânula externa de aço funciona como eletrodo de referência, enquanto o fio "
    "de cobre interno registra o sinal elétrico em relação a essa referência. Como as duas "
    "superfícies de registro ficam extremamente próximas uma da outra, o eletrodo é altamente "
    "seletivo — capta apenas os potenciais de ação das fibras musculares na vizinhança imediata "
    "da ponta, em vez de uma mistura de sinais de fibras distantes.\n\n"
    "Importância clínica: uma década depois, esse eletrodo permitiu a Denny-Brown e Pennybacker "
    "diferenciar doenças miogênicas (do músculo) de neurogênicas (do nervo, como a ELA), "
    "isolando fibras desnervadas (fibrilações) de neurônios motores disparando (fasciculações). "
    "Hoje, a EMG diagnóstica com eletrodo de agulha continua sendo a aplicação mais relevante e "
    "usada em neurofisiologia clínica no mundo todo.",
    y_start=0.42)
footer(fig, page_num); page_num += 1
pdf.savefig(fig); plt.close(fig)

# ============================================================ PAGE: Cadeia de sinal (diagrama de blocos)
fig = new_page()
header(fig, "4. Cadeia de sinal do eletromiógrafo", "Do eletrodo ao conversor A/D")

ax = fig.add_axes([0.04, 0.55, 0.92, 0.32])
ax.set_xlim(0, 10)
ax.set_ylim(0, 2)
ax.axis("off")

blocks = [
    "Eletrodos\nde superfície",
    "Pré-amplificador\n(INA128, ganho 11,4)",
    "Filtro\npassa-alta\n20 Hz, 2ª ordem",
    "Amplificador\n2ª etapa\n(inversor)",
    "Filtro\npassa-baixa\n500 Hz, 4ª ordem",
    "ADC\n2000 Hz",
]
n = len(blocks)
bw, gap = 1.42, 0.15
x0 = 0.1
for i, label in enumerate(blocks):
    x = x0 + i * (bw + gap)
    box = mpatches.FancyBboxPatch((x, 0.5), bw, 1.0, boxstyle="round,pad=0,rounding_size=0.06",
                                    linewidth=1.4, edgecolor=ACCENT, facecolor="#eef5f6")
    ax.add_patch(box)
    ax.text(x + bw / 2, 1.0, label, fontsize=7, color=DARK, ha="center", va="center", linespacing=1.3)
    if i < n - 1:
        ax.annotate("", xy=(x + bw + gap - 0.02, 1.0), xytext=(x + bw + 0.02, 1.0),
                    arrowprops=dict(arrowstyle="->", color=ACCENT, linewidth=1.5))

body_text(fig,
    "Ganho total do circuito: aproximadamente 2900 (necessário porque o sinal de EMG de "
    "superfície é muito fraco: tipicamente 0–6 mV pico a pico).\n\n"
    "Pré-amplificador: fica o mais próximo possível dos eletrodos, com alta impedância de "
    "entrada, forte rejeição de sinal DC e alto CMRR (razão de rejeição de modo comum). Usa um "
    "amplificador de instrumentação INA128 (Texas Instruments), escolhido por seu alto CMRR, "
    "baixa tensão de offset e baixa deriva, junto com um amplificador operacional OPA2604 para "
    "referência e guarda. O ganho dessa primeira etapa é propositalmente baixo (11,4, definido "
    "por dois resistores de 2,4 kΩ) — um ganho inicial alto amplificaria demais o ruído bruto e "
    "saturaria as etapas seguintes.\n\n"
    "Conversor A/D: o sinal final filtrado é amostrado a 2000 Hz (bem acima do limite de Nyquist "
    "para a banda útil do EMG, até 500 Hz).",
    y_start=0.44)
footer(fig, page_num); page_num += 1
pdf.savefig(fig); plt.close(fig)

# ============================================================ PAGE: Filtros (resposta em frequência)
fig = new_page()
header(fig, "5. Filtros — resposta em frequência", "Passa-alta 20 Hz (2ª ordem) + passa-baixa 500 Hz (4ª ordem)")

# Compute approximate magnitude responses (Butterworth as illustrative
# equivalent of the paper's Sallen-Key filters — same order & cutoffs).
fs = 5000
hpf_order, hpf_fc = 2, 20
lpf_order, lpf_fc = 4, 500  # implemented as 2 cascaded 2nd-order @ 709 Hz in the paper

b_hp, a_hp = signal.butter(hpf_order, hpf_fc, btype="highpass", fs=fs)
b_lp, a_lp = signal.butter(lpf_order, lpf_fc, btype="lowpass", fs=fs)

w = np.logspace(np.log10(1), np.log10(2000), 2000)
_, h_hp = signal.freqz(b_hp, a_hp, worN=w, fs=fs)
_, h_lp = signal.freqz(b_lp, a_lp, worN=w, fs=fs)
h_total = h_hp * h_lp
mag_db = 20 * np.log10(np.abs(h_total) + 1e-12)

ax = fig.add_axes([0.12, 0.58, 0.78, 0.28])
ax.semilogx(w, mag_db, color=ACCENT, linewidth=2)
ax.axvline(20, color="#c9832f", linestyle="--", linewidth=1, label="20 Hz (corte HPF)")
ax.axvline(500, color="#b5424a", linestyle="--", linewidth=1, label="500 Hz (corte LPF)")
ax.axhspan(-3, 2, color="#e9edf0", alpha=0.6, zorder=0)
ax.set_xlim(1, 2000)
ax.set_ylim(-60, 5)
ax.set_xlabel("Frequência (Hz)", fontsize=9, color=GRAY)
ax.set_ylabel("Ganho (dB)", fontsize=9, color=GRAY)
ax.set_title("Resposta combinada (aproximação Butterworth equivalente)", fontsize=9, color=GRAY)
ax.tick_params(labelsize=8)
ax.legend(fontsize=7.5, loc="lower center")
ax.grid(True, which="both", linewidth=0.4, alpha=0.5)

body_text(fig,
    "Topologia: Sallen-Key (fonte de tensão controlada por tensão) em ambos os filtros. O "
    "gráfico acima usa uma aproximação Butterworth de mesma ordem e mesmos cortes apenas para "
    "ilustrar o formato da resposta — os valores de corte (20 Hz e 500 Hz) são exatamente os do "
    "artigo.\n\n"
    "Passa-alta (20 Hz): testaram 2ª ordem (–12 dB/oitava) contra 4ª ordem (–24 dB/oitava), "
    "ambos com corte em 20 Hz. Dobrar a inclinação trouxe pouca melhora prática na faixa de "
    "0–15 Hz, então a versão mais simples (2ª ordem) foi escolhida para o circuito final.\n\n"
    "Passa-baixa (500 Hz): o alvo final é 4ª ordem, –24 dB/oitava, obtido em cascata de dois "
    "filtros idênticos de 2ª ordem, cada um com corte próprio em 709 Hz (–12 dB/oitava cada), "
    "um antes e outro depois da segunda etapa de amplificação. Também funciona como filtro "
    "anti-aliasing antes do ADC.",
    y_start=0.50)
footer(fig, page_num); page_num += 1
pdf.savefig(fig); plt.close(fig)

# ============================================================ PAGE: Ruído e mitigação (tabela)
fig = new_page()
header(fig, "6. Fontes de ruído e mitigação", "")

rows = [
    ("Artefato de movimento", "0–20 Hz\n(cabos, interface eletrodo-pele,\ndisparo quase-aleatório das UMs)",
     "Filtro passa-alta 2ª ordem, 20 Hz"),
    ("Ruído de alta frequência", "Radiação eletromagnética\nambiente", "Filtro passa-baixa 4ª ordem, 500 Hz\n(também atua como anti-aliasing)"),
    ("Interferência da rede elétrica", "50/60 Hz + harmônicos", "NÃO recomendam filtro notch — destruiria\nsinal útil (30–150 Hz). Recomendam\nalgoritmos de filtragem adaptativa"),
]

ax = fig.add_axes([0.06, 0.55, 0.88, 0.3])
ax.set_xlim(0, 3)
ax.set_ylim(0, 4)
ax.axis("off")
headers = ["Fonte de ruído", "Faixa / causa", "Mitigação"]
col_x = [0.05, 1.05, 2.05]
for cx, h in zip(col_x, headers):
    ax.text(cx, 3.7, h, fontsize=9.5, fontweight="bold", color=DARK)
ax.plot([0, 3], [3.5, 3.5], color=ACCENT, linewidth=1.2)
for i, (a, b, c) in enumerate(rows):
    y = 3.1 - i * 1.1
    ax.text(col_x[0], y, a, fontsize=8.3, color=GRAY, va="top", fontweight="bold")
    ax.text(col_x[1], y, b, fontsize=8, color=GRAY, va="top", linespacing=1.4)
    ax.text(col_x[2], y, c, fontsize=8, color=GRAY, va="top", linespacing=1.4)
    if i < len(rows) - 1:
        ax.plot([0, 3], [y - 0.9, y - 0.9], color=LIGHT, linewidth=0.8)

body_text(fig,
    "Ponto importante para a prova/apresentação: diferente de outros sinais biológicos (como o "
    "ECG), o artigo especificamente NÃO recomenda o uso de filtro notch de 50/60 Hz no EMG. "
    "Isso porque a energia útil do sinal de EMG está concentrada justamente na faixa de 30–150 Hz "
    "— um notch nessa região destruiria informação fisiológica relevante e ainda assim não "
    "removeria toda a distorção harmônica não-linear da rede elétrica. Por isso a solução "
    "recomendada é o uso de algoritmos de filtragem adaptativa.",
    y_start=0.44)
footer(fig, page_num); page_num += 1
pdf.savefig(fig); plt.close(fig)

# ============================================================ PAGE: Aplicação — mão protética
fig = new_page()
header(fig, "7. Aplicação — mão robótica", "Controle mioelétrico via EMG de superfície")

body_text(fig,
    "Contexto e objetivo: o circuito de amplificação e filtragem descrito nas seções anteriores "
    "foi desenvolvido especificamente para engenharia de reabilitação e controle mioelétrico de "
    "próteses/mãos robóticas. O objetivo explícito de engenharia era construir um circuito "
    "pequeno o suficiente para caber dentro de uma mão robótica com espaço limitado, processando "
    "o sinal localmente para comandar os movimentos.\n\n"
    "Validação experimental: para testar a eficácia do circuito nessa aplicação real, os "
    "pesquisadores coletaram sinais de EMG do antebraço humano durante dois movimentos motores "
    "específicos necessários para próteses:\n\n"
    "• Preensão esférica (\"ball squeezing\"): um dos seis tipos básicos de preensão de mão "
    "propostos por N. Fukaya — testado pedindo ao sujeito para apertar uma bola de borracha.\n\n"
    "• Flexão de antebraço: testada segurando uma garrafa de água pendurada na mão.\n\n"
    "Essa é a ponte entre a instrumentação (amplificador + filtros) e a aplicação clínica/"
    "tecnológica: o mesmo sinal que serve para diagnóstico (Miastenia Gravis, Túnel do Carpo, "
    "ELA) também serve como fonte de comando para dispositivos assistivos.",
    y_start=0.85)
footer(fig, page_num); page_num += 1
pdf.savefig(fig); plt.close(fig)

# ============================================================ PAGE: Referências
fig = new_page()
header(fig, "Referências (fontes verificadas)", "")
body_text(fig,
    "As informações técnicas e históricas deste guia foram extraídas e verificadas diretamente "
    "das seguintes fontes, adicionadas pelo usuário ao NotebookLM:\n\n"
    "1. Artigo sobre o legado de Edgar Adrian e Detlev Bronk — \"The neural control of movement: "
    "a century of in vivo motor unit recordings is the legacy of Adrian and Bronk\" — "
    "publicado em periódico indexado no PMC (PubMed Central).\n\n"
    "2. \"Surface EMG Signal Amplification and Filtering\" — International Journal of Computer "
    "Applications (IJCA), volume 82, número 1.\n\n"
    "Observação: uma terceira fonte adicionada ao notebook — \"History of electromyography and "
    "nerve conduction studies: A tribute to the founding fathers\" (ResearchGate) — não pôde ser "
    "utilizada porque o link salvou uma página de erro de acesso negado, não o conteúdo do "
    "artigo. Recomenda-se reenviar essa fonte (PDF direto) caso queira aprofundar ainda mais o "
    "histórico.\n\n"
    "Formate estas referências em ABNT antes de incluí-las no trabalho final, seguindo o padrão "
    "usado nos trabalhos de referência da disciplina.",
    y_start=0.85)
footer(fig, page_num); page_num += 1
pdf.savefig(fig); plt.close(fig)

pdf.close()
print("PDF gerado:", OUT)
print("Total de páginas:", page_num - 1)
