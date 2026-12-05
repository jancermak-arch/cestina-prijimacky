import os, sys
from make_pdf import *
from content import TOPICS
from sets_all import SETS, TASK2PDF
LV = {1: 'Úroveň 1 – základní', 2: 'Úroveň 2 – pokročilá'}

def drive_title(code, lvl, idx, name):
    return '%s Úroveň %d – cvičení %02d (%s).pdf' % (code, lvl, idx, name)

def set_pdf(t, lvl, idx, name, items, path):
    kor = bool(t.get('korektura'))
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=16*mm, bottomMargin=16*mm,
                            title='%s %s – %s – cvičení %d' % (t['code'], t['title'], LV[lvl], idx), author='Jan Čermák')
    sub = '%s · %s' % (LV[lvl], name)
    def head(story, kontrola):
        if not kontrola:
            hdr = Table([[Paragraph('Příjmení a jméno:', S['small']), '', Paragraph('Datum:', S['small']), '', Paragraph('Hodnocení:', S['small']), '']],
                        colWidths=[48*mm, 44*mm, 20*mm, 28*mm, 30*mm, 0*mm])
            hdr.setStyle(TableStyle([('LINEBELOW', (1, 0), (1, 0), 0.8, INK), ('LINEBELOW', (3, 0), (3, 0), 0.8, INK), ('VALIGN', (0, 0), (-1, -1), 'BOTTOM'), ('LEFTPADDING', (0, 0), (-1, -1), 2)]))
            story += [hdr, Spacer(1, 6*mm)]
        story.append(Paragraph(X('%s  %s' % (t['code'], t['title'])) + ('  –  KONTROLA' if kontrola else ''), S['h1']))
        story.append(Paragraph(X(sub), ParagraphStyle('lv', parent=S['small'], textColor=BLUE)))
        story.append(Spacer(1, 3*mm))
    story = []
    head(story, False); pomucka(story, t)
    if kor:
        task = t['task1pdf'] if lvl == 1 else TASK2PDF[t['code']]
    else:
        task = t['task1'] if lvl == 1 else t['task2']
        if t['code'] == 'PRA-09': task += ' Do závorky napiš čárku, nebo ji nech prázdnou.'
    story.append(Paragraph('<b>Úkol:</b> ' + X(task), S['body'])); story.append(Spacer(1, 3*mm))
    seqs = [(kparse if kor else parse)(s) for s in items]
    def body(mode):
        k = 0; keys = []; paras = []
        for i, sq in enumerate(seqs):
            if kor:
                html = []
                for kind, v in sq:
                    if kind == 't': html.append(X(v))
                    else:
                        k += 1; keys.append((k, v))
                        html.append(X(v['w']) if mode == 'q' else '<strike>%s</strike> <font color="#1F8A4C"><b>%s</b></font><super><font color="#E63946" size="8">%d</font></super>' % (X(v['w']), X(v['r']), k))
                html = ''.join(html)
            else:
                html, k, ks = render(sq, mode, k); keys += ks
            paras.append(Paragraph('<b>%d.</b>&nbsp;&nbsp;%s' % (i + 1, html), S['sent']) if lvl == 1 else Paragraph(html, S['text']))
        return paras, keys
    q, keys = body('q')
    if lvl == 2: story.append(Paragraph(X(name), S['h2']))
    story += q
    story.append(PageBreak()); head(story, True)
    a, _ = body('a')
    if lvl == 2: story.append(Paragraph(X(name), S['h2']))
    story += a
    story.append(Spacer(1, 3*mm))
    if kor:
        story.append(Paragraph('Počet chyb v textu: <b>%d</b>' % len(keys), S['small'])); story.append(Spacer(1, 3*mm))
        story.append(keytable([[str(i), X(v['w']), '<b>%s</b>' % X(v['r']), X(v['why'])] for i, v in keys], ['č.', 'Chybně', 'Správně', 'Proč']))
        nch = 0
    else:
        nch = sum(1 for _, g in keys if g['ch'])
        story.append(Paragraph('Počet míst k doplnění: <b>%d</b> · z toho chytáků: <b><font color="#E63946">%d</font></b> (označené vykřičníkem)' % (len(keys), nch), S['small']))
        story.append(Spacer(1, 3*mm))
        story.append(keytable([[str(i), '<b>%s</b>' % X(',' if g['a'] == ',' else ('bez čárky' if g['a'] == 'bez' else g['a'])),
                                X(g['r']) + (' <font color="#E63946"><b>CHYTÁK</b></font>' if g['ch'] else '')] for i, g in keys], ['č.', 'Správně', 'Zdůvodnění']))
    doc.build(story)
    return len(keys), nch

if __name__ == '__main__':
    codes = sys.argv[1:] or list(SETS)
    os.makedirs('pdfsets', exist_ok=True)
    for code in codes:
        t = [x for x in TOPICS if x['code'] == code][0]
        B, A = SETS[code]
        for lvl, sets in ((1, B), (2, A)):
            for i, (name, items) in enumerate(sets, 1):
                items = items if lvl == 1 else [items]
                fn = 'pdfsets/%s_U%d_cviceni%02d.pdf' % (code, lvl, i)
                n, c = set_pdf(t, lvl, i, name, items, fn)
                assert n == 10, (fn, n)
                print(fn, n, c)
