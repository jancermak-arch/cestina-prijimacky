import os, sys
from make_pdf import *
from sets_pra01 import A, B
from mix_pra01 import MIX
from content import TOPICS

def set_pdf(t, lvl, idx, name, items, path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=16*mm, bottomMargin=16*mm,
                            title='%s %s – %s – cvičení %d' % (t['code'], t['title'], LEVEL[lvl], idx), author='Jan Čermák')
    sub = ('%s · Cvičení %d' % (LEVEL[lvl], idx)) if lvl == 3 else '%s · Cvičení %d: %s' % (LEVEL[lvl], idx, name)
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
    story.append(Paragraph('<b>Úkol:</b> ' + X('Doplň i/í, nebo y/ý.' if lvl != 2 else 'Doplň i/í, nebo y/ý do celého textu. Pozor na stejně znějící slova a slova, která mezi vyjmenovaná nepatří.'), S['body']))
    story.append(Spacer(1, 3*mm))
    seqs = [parse(s) for s in items]
    def body(mode):
        k = 0; keys = []; paras = []
        for i, sq in enumerate(seqs):
            html, k, ks = render(sq, mode, k); keys += ks
            paras.append(Paragraph('<b>%d.</b>&nbsp;&nbsp;%s' % (i + 1, html), S['sent']) if lvl != 2 else Paragraph(html, S['text']))
        return paras, keys
    q, keys = body('q'); story += q
    story.append(PageBreak()); head(story, True)
    a, _ = body('a'); story += a
    nch = sum(1 for _, g in keys if g['ch'])
    story += [Spacer(1, 3*mm), Paragraph('Počet míst k doplnění: <b>%d</b> · z toho chytáků: <b><font color="#E63946">%d</font></b> (označené vykřičníkem)' % (len(keys), nch), S['small']), Spacer(1, 3*mm)]
    story.append(keytable([[str(i), '<b>%s</b>' % X(g['a']), X(g['r']) + (' <font color="#E63946"><b>CHYTÁK</b></font>' if g['ch'] else '')] for i, g in keys], ['č.', 'Správně', 'Zdůvodnění']))
    doc.build(story)
    return len(keys), nch

if __name__ == '__main__':
    t = [x for x in TOPICS if x['code'] == 'PRA-01'][0]
    os.makedirs('pdf01', exist_ok=True)
    for lvl, sets in ((3, MIX),):
        for i, (name, items) in enumerate(sets, 1):
            fn = 'pdf01/PRA-01_U%d_cviceni%02d.pdf' % (lvl, i)
            print(fn, set_pdf(t, lvl, i, name, items, fn))
