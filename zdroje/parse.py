import re
from content import TOPICS
GAP=re.compile(r'\{(!?)([^|{}]*)\|([^|{}]*)\|([^{}]*)\}')
KOR=re.compile(r'\[\[([^>\]]*)>([^|\]]*)\|([^\]]*)\]\]')
def parse(s):
    out=[];pos=0
    for m in GAP.finditer(s):
        out.append(('t',s[pos:m.start()]))
        out.append(('g',dict(a=m.group(2),o=m.group(3).split('/'),r=m.group(4),ch=bool(m.group(1)))))
        pos=m.end()
    out.append(('t',s[pos:]));return out
def kparse(s):
    out=[];pos=0
    for m in KOR.finditer(s):
        out.append(('t',s[pos:m.start()]));out.append(('k',dict(w=m.group(1),r=m.group(2),why=m.group(3))));pos=m.end()
    out.append(('t',s[pos:]));return out
def ngaps(seq): return sum(1 for x in seq if x[0] in 'gk')
