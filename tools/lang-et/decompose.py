import json, re, collections, sys
R='C:/temp/chipped-port/chipped/'
en=json.load(open(R+'common/src/main/generated/resources/assets/chipped/lang/en_us.json',encoding='utf-8'))
mcen=json.load(open('mc_en_us.json',encoding='utf-8'))
src=open(R+'common/src/main/java/earth/terrarium/chipped/common/palette/Palettes.java').read()
pats=sorted(set(re.findall(r'"([a-z_%]+)"',src)))
vanilla={k.split('.',2)[2] for k in mcen if k.startswith('block.minecraft.')}|{'borderless_bricks'}
rows=[]; un=[]
for k,v in en.items():
    if not k.startswith('block.chipped.'): continue
    i=k.split('.',2)[2]; best=None
    for p in pats:
        if '%' in p:
            a,b=p.split('%')
            if i.startswith(a) and i.endswith(b) and len(i)>len(a)+len(b):
                base=i[len(a):len(i)-len(b)] if b else i[len(a):]
                if base in vanilla:
                    if best is None or len(base)>len(best[1]): best=(p,base)
        elif p==i: best=(p,None)
    if best: rows.append((k,v,best[0],best[1]))
    else: un.append((k,v))
json.dump(rows,open('rows.json','w'),indent=0)
print('matched',len(rows),'unmatched',len(un))
print('patterns used',len({r[2] for r in rows}),'bases',len({r[3] for r in rows if r[3]}))
for u in un: print(u)
