import os, re
from xml.sax.saxutils import escape as _X
X=lambda s:_X(s).replace('→','»')
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from content import TOPICS
from parse import parse, kparse

pdfmetrics.registerFont(TTFont('OD', 'fonts/OD-400.ttf'))
pdfmetrics.registerFont(TTFont('ODB', 'fonts/OD-700.ttf'))
from reportlab.lib.fonts import addMapping
addMapping('OD', 0, 0, 'OD'); addMapping('OD', 1, 0, 'ODB'); addMapping('OD', 0, 1, 'OD'); addMapping('OD', 1, 1, 'ODB')

INK = colors.HexColor('#1b1b2f'); YEL = colors.HexColor('#FFE45C'); RED = colors.HexColor('#E63946'); BLUE = colors.HexColor('#2B59C3'); GRN = colors.HexColor('#1F8A4C')
S = dict(
  body=ParagraphStyle('b', fontName='OD', fontSize=12, leading=23, textColor=INK),
  text=ParagraphStyle('t', fontName='OD', fontSize=12, leading=27, textColor=INK, spaceAfter=4),
  sent=ParagraphStyle('s', fontName='OD', fontSize=12, leading=22, textColor=INK, leftIndent=26, firstLineIndent=-26, spaceAfter=2),
  h1=ParagraphStyle('h1', fontName='ODB', fontSize=17, leading=24, textColor=INK, spaceAfter=2),
  h2=ParagraphStyle('h2', fontName='ODB', fontSize=13, leading=20, textColor=BLUE, spaceBefore=6, spaceAfter=4),
  small=ParagraphStyle('sm', fontName='OD', fontSize=12, leading=19, textColor=INK),
  cell=ParagraphStyle('c', fontName='OD', fontSize=12, leading=17, textColor=INK),
)
LEVEL = {1: 'Úroveň 1 – základní', 2: 'Úroveň 2 – pokročilá', 3: 'Smíšená vyjmenovaná slova'}

ARROW=lambda s: s.replace('→','»')
def blank(g):
    a = g['a']
    if a in (',', 'bez'):
        return '<font color="#2B59C3">(&nbsp;&nbsp;&nbsp;)</font>'
    n = max(len(o) for o in g['o'])
    return '<u>' + '&nbsp;' * (3 + 2 * n) + '</u>'

def filled(g, i):
    a = g['a']; show = ',' if a == ',' else ('–' if a == 'bez' else a)
    mark = '<super><font color="#E63946" size="8">%d!</font></super>' % i if g['ch'] else '<super><font color="#2B59C3" size="8">%d</font></super>' % i
    return '<font color="#1F8A4C"><b><u>%s</u></b></font>%s' % (X(show), mark)

def render(seq, mode, start):
    out = []; k = start; keys = []
    for kind, v in seq:
        if kind == 't': out.append(X(v))
        elif kind == 'g':
            k += 1; keys.append((k, v))
            out.append(blank(v) if mode == 'q' else filled(v, k))
    return ''.join(out), k, keys

def header(story, t, lvl, kontrola=False):
    hdr = Table([[Paragraph('Příjmení a jméno:', S['small']), '', Paragraph('Datum:', S['small']), '', Paragraph('Hodnocení:', S['small']), '']],
                colWidths=[48*mm, 44*mm, 20*mm, 28*mm, 30*mm, 0*mm])
    hdr.setStyle(TableStyle([('LINEBELOW', (1, 0), (1, 0), 0.8, INK), ('LINEBELOW', (3, 0), (3, 0), 0.8, INK), ('LINEBELOW', (5, 0), (5, 0), 0.8, INK), ('VALIGN', (0, 0), (-1, -1), 'BOTTOM'), ('LEFTPADDING', (0, 0), (-1, -1), 2)]))
    if not kontrola:
        story += [hdr, Spacer(1, 6*mm)]
    title = '%s  %s' % (t['code'], t['title'])
    story.append(Paragraph(X(title) + ('  –  KONTROLA' if kontrola else ''), S['h1']))
    story.append(Paragraph(X(LEVEL[lvl]) + ((' · ' + X(t['l2title'])) if lvl == 2 and t.get('l2title') and not t.get('korektura') else ''), ParagraphStyle('lv', parent=S['small'], textColor=BLUE)))
    story.append(Spacer(1, 3*mm))

def pomucka(story, t):
    p = Table([[Paragraph('<b>Pomůcka:</b> ' + X(t['pomucka']), S['cell'])]], colWidths=[170*mm])
    p.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), YEL), ('BOX', (0, 0), (-1, -1), 1.5, INK), ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 8)]))
    story += [p, Spacer(1, 4*mm)]

def keytable(rows, head):
    data = [[Paragraph('<b>%s</b>' % h, S['cell']) for h in head]] + [[Paragraph(c, S['cell']) for c in r] for r in rows]
    w = [12*mm, 30*mm, 128*mm] if len(head) == 3 else [11*mm, 38*mm, 38*mm, 83*mm]
    tb = Table(data, colWidths=w, repeatRows=1)
    tb.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.6, INK), ('BACKGROUND', (0, 0), (-1, 0), YEL), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    return tb

def gap_pdf(t, lvl, path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=16*mm, bottomMargin=16*mm,
                            title='%s %s – %s' % (t['code'], t['title'], LEVEL[lvl]), author='Jan Čermák')
    story = []
    header(story, t, lvl); pomucka(story, t)
    task = t['task1'] if lvl == 1 else t['task2']
    if t['code'] == 'PRA-09': task += ' Do závorky napiš čárku, nebo ji nech prázdnou.'
    story.append(Paragraph('<b>Úkol:</b> ' + X(task), S['body'])); story.append(Spacer(1, 3*mm))
    seqs = [parse(s) for s in t['l1']] if lvl == 1 else [parse(t['l2'])]
    def body(mode):
        k = 0; keys = []; paras = []
        for i, sq in enumerate(seqs):
            html, k, ks = render(sq, mode, k); keys += ks
            if lvl == 1: paras.append(Paragraph('<b>%d.</b>&nbsp;&nbsp;%s' % (i + 1, html), S['sent']))
            else: paras.append(Paragraph(html, S['text']))
        return paras, keys
    q, keys = body('q'); story += q
    story.append(PageBreak())
    header(story, t, lvl, kontrola=True)
    a, _ = body('a'); story += a
    nch = sum(1 for _, g in keys if g['ch'])
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph('Počet míst k doplnění: <b>%d</b> · z toho chytáků: <b><font color="#E63946">%d</font></b> (označené vykřičníkem)' % (len(keys), nch), S['small']))
    story.append(Spacer(1, 3*mm))
    rows = [[str(i), '<b>%s</b>' % X(',' if g['a'] == ',' else ('bez čárky' if g['a'] == 'bez' else g['a'])),
             X(g['r']) + (' <font color="#E63946"><b>CHYTÁK</b></font>' if g['ch'] else '')] for i, g in keys]
    story.append(keytable(rows, ['č.', 'Správně', 'Zdůvodnění']))
    doc.build(story)
    return len(keys), nch

def kor_pdf(t, lvl, path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=16*mm, bottomMargin=16*mm,
                            title='%s %s – %s' % (t['code'], t['title'], LEVEL[lvl]), author='Jan Čermák')
    story = []
    header(story, t, lvl); pomucka(story, t)
    story.append(Paragraph('<b>Úkol:</b> ' + X(t['task1pdf'] if lvl == 1 else t['task2pdf']), S['body'])); story.append(Spacer(1, 3*mm))
    parts = [(None, s) for s in t['l1sent']] if lvl == 1 else t['l2parts']
    def body(mode):
        paras = []; keys = []; k = 0
        for i, (ttl, s) in enumerate(parts):
            html = []
            for kind, v in kparse(s):
                if kind == 't': html.append(X(v))
                else:
                    k += 1; keys.append((k, v))
                    if mode == 'q': html.append(X(v['w']))
                    else: html.append('<strike>%s</strike> <font color="#1F8A4C"><b>%s</b></font><super><font color="#E63946" size="8">%d</font></super>' % (X(v['w']), X(v['r']), k))
            h = ''.join(html)
            if lvl == 1: paras.append(Paragraph('<b>%d.</b>&nbsp;&nbsp;%s' % (i + 1, h), S['sent']))
            else: paras += [Paragraph(X(ttl), S['h2']), Paragraph(h, S['text'])]
        return paras, keys
    q, keys = body('q'); story += q
    story.append(PageBreak()); header(story, t, lvl, kontrola=True)
    a, _ = body('a'); story += a; story.append(Spacer(1, 4*mm))
    rows = [[str(i), X(v['w']), '<b>%s</b>' % X(v['r']), X(v['why'])] for i, v in keys]
    story.append(keytable(rows, ['č.', 'Chybně', 'Správně', 'Proč']))
    doc.build(story)
    return len(keys), 0

if __name__ == '__main__':
    os.makedirs('pdf', exist_ok=True)
    for t in TOPICS:
        for lvl in (1, 2):
            name = '%s_%s_uroven%d.pdf' % (t['code'], re.sub(r'[^A-Za-z0-9]+', '_', __import__('unicodedata').normalize('NFKD', t['title']).encode('ascii', 'ignore').decode()).strip('_'), lvl)
            fn = kor_pdf if t.get('korektura') else gap_pdf
            n, c = fn(t, lvl, 'pdf/' + name)
            print(name, n, c)
