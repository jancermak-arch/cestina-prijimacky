import json,base64
from content import TOPICS
from parse import parse,kparse,ngaps
from pdfids import IDS,SETS01
from sets_pra01 import A as SA,B as SB
from mix_pra01 import MIX
from sets_all import SETS, TASK2
from pdfids_sets import SETIDS
from folders import FOLDERS
from cats import annotate
F='fonts/od2-%s.woff2'
out=[]
for t in TOPICS:
    d={k:t[k] for k in ['code','title','sub','lead','task1','task2','online','videos']}
    d['vyklad']=t['vyklad'] if t['vyklad']=='VS' else [list(b) for b in t['vyklad']]
    if t['code']=='PRA-02':
        d['vyklad_img']='data:image/jpeg;base64,'+base64.b64encode(open('img/pra02_vyklad.jpg','rb').read()).decode()
        d['vyklad_canva']='https://www.canva.com/d/CJ2DBNvp1hVvdPx'
    d['pdf']=['https://drive.google.com/file/d/%s/view'%i for i in IDS[t['code']]]
    if t.get('korektura'):
        d['korektura']=True
        d['l1k']=[[list(x) for x in kparse(s)] for s in t['l1sent']]
        d['l2k']=[[ttl,[list(x) for x in kparse(s)]] for ttl,s in t['l2parts']]
        d['n1']=sum(ngaps(kparse(s)) for s in t['l1sent']); d['n2']=sum(ngaps(kparse(s)) for _,s in t['l2parts'])
    else:
        d['l1']=[[list(x) for x in parse(s)] for s in t['l1']]; d['l2']=[list(x) for x in parse(t['l2'])]; d['l2title']=t['l2title']
        d['n1']=sum(ngaps(parse(s)) for s in t['l1']); d['n2']=ngaps(parse(t['l2']))
    if t['code']=='PRA-01':
        U='https://drive.google.com/file/d/%s/view'
        import sets_pra01v2 as V1
        d['img_vy']='data:image/jpeg;base64,'+base64.b64encode(open('img/pra01_vy.jpg','rb').read()).decode()
        d['img_pairs']='data:image/jpeg;base64,'+base64.b64encode(open('img/pra01_dvojice.jpg','rb').read()).decode()
        IDS3=json.load(open('v3_ids.json')) if __import__('os').path.exists('v3_ids.json') else {}
        pdf=lambda k: U%IDS3[k] if k in IDS3 else '#'
        VT='Doplň i/í, nebo y/ý. Slova jsou ze všech řad vyjmenovaných slov.'
        mk=lambda L,key,g,plain=False,task=None,text=False:[dict(name=x[0],grp=g,plain=plain,**({'task':task} if task else {}),seqs=([[list(y) for y in annotate('PRA-01',parse(x[1]))]] if text else [[list(y) for y in annotate('PRA-01',parse(q))] for q in x[1]]),pdf=pdf('PRA-01|%s|%d'%(key,i))) for i,x in enumerate(L)]
        d['sets']={'1':mk(V1.LETTERS,'pis','Podle písmen')+mk(V1.MIXE,'mixz','Mix vyjmenovaných slov',True,VT),
                   '2':mk(V1.TEXTS,'txt','Texty',text=True)+mk(V1.MIXH,'mixp','Mix vyjmenovaných slov',True,VT)}
        d['task1']='Doplň i/í, nebo y/ý.'
        d['task2']='Doplň i/í, nebo y/ý do celého textu. Pozor na stejně znějící slova a slova, která mezi vyjmenovaná nepatří.'
        d['pdffolder']='https://drive.google.com/drive/folders/1K4LtnLUMDT5Oidj8FW4PTKygldMWIdei'
    elif t['code']=='PRA-02':
        import sets_pra02v3 as V
        IDS3=json.load(open('v3_ids.json')) if __import__('os').path.exists('v3_ids.json') else {}
        U='https://drive.google.com/file/d/%s/view'
        pdf=lambda k: U%IDS3[k] if k in IDS3 else '#'
        P=lambda x: annotate('PRA-02',parse(x))
        mk=lambda L,key,g,plain=False:[dict(name=n,grp=g,plain=plain,seqs=[[list(x) for x in P(q)] for q in items],pdf=pdf('PRA-02|%s|%d'%(key,i))) for i,(n,items) in enumerate(L)]
        d['sets']={'1':mk(V.R,'rod','Podle rodů')+mk(V.MZ,'mixz','Mix – lehčí slova',True),'2':mk(V.MP,'mixp','Mix – těžší slova a chytáky',True)}
        d['task1']=d['task2']='Doplň i/í, nebo y/ý. Urči si rod, vzor a pád.'
        d['pdffolder']='https://drive.google.com/drive/folders/'+FOLDERS['PRA-02']
        for k in ('l1','l2','l1k','l2k'): d.pop(k,None)
    elif t['code'] in SETS:
        U='https://drive.google.com/file/d/%s/view'
        B,A=SETS[t['code']]; P0=kparse if t.get('korektura') else parse; P=lambda x,c=t['code'],P0=P0: annotate(c,P0(x))
        ids=SETIDS[t['code']]
        IDS3=json.load(open('v3_ids.json')) if __import__('os').path.exists('v3_ids.json') else {}
        pu=lambda l,i,c=t['code']: U%IDS3.get('%s|u%d|%d'%(c,l,i),ids[l][i])
        d['sets']={'1':[dict(name=n,seqs=[[list(x) for x in P(s)] for s in items],pdf=pu(1,i)) for i,(n,items) in enumerate(B)],
                   '2':[dict(name=n,seqs=[[list(x) for x in P(x0)]],pdf=pu(2,i)) for i,(n,x0) in enumerate(A)]}
        d['pdffolder']='https://drive.google.com/drive/folders/'+FOLDERS[t['code']]
        if t['code'] in TASK2: d['task2']=TASK2[t['code']]
        for k in ('l1','l2','l1k','l2k'): d.pop(k,None)
    out.append(d)
h=open('template.html').read()
for w in ('400','700'):
    for s,f in (('latin','latin'),('ext','latin-ext')):
        h=h.replace('__LX_%s_%s__'%(s,w),base64.b64encode(open('fonts/lexend-%s-%s-normal.woff2'%(f,w),'rb').read()).decode())
import cermat
h=h.replace('__CER__',json.dumps(cermat.build(),ensure_ascii=False).replace('</','<\\/'))
h=h.replace('__DATA__',json.dumps(out,ensure_ascii=False).replace('</','<\\/'))
open('/home/claude/web/index.html','w').write(h); print(len(h))
