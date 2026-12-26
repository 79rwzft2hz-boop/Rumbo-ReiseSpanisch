import json,sys,pathlib
from dialogs import D,G
root=pathlib.Path(__file__).resolve().parent; p=root.parent/'SpanischReise';categories=[];vocab=[]
for line in (p/'vocab.txt').read_text().splitlines():
 if not line:continue
 if line.startswith('# '):categories.append(line[2:]);continue
 a=line.split('|');assert 2<=len(a)<=3,line
 vocab.append(dict(id=len(vocab),cat=len(categories)-1,es=a[0],de=a[1],alt=a[2].split(';') if len(a)==3 else []))
dialogs=[]
for i,(title,cat,scene,lines) in enumerate(D):
 turns=[]
 for l in lines.splitlines():
  a,b,c=l.split('|');turns.append(dict(prompt=a,intent=b,answers=c.split(';')))
 dialogs.append(dict(id=i,title=title,cat=cat,scene=scene,turns=turns))
data=dict(categories=categories,vocab=vocab,dialogs=dialogs,grammar=[dict(title=a,rule=b,items=c) for a,b,c in G]);html=(root/'template.html').read_text().replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('</','<\\/'));(p/'rumbo.html').write_text(html);(root.parent/'Rumbo_ReiseSpanisch.html').write_text(html); print(len(vocab),len(dialogs),len(G),len(html))
