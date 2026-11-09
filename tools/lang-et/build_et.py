import json, re, sys
sys.path.insert(0, '.')
from et_bases import forms
from et_patterns import P, EXTRA
R = 'C:/temp/chipped-port/chipped/'
en = json.load(open(R + 'common/src/main/generated/resources/assets/chipped/lang/en_us.json', encoding='utf-8'))
mcet = json.load(open('mc_et_ee.json', encoding='utf-8'))
rows = json.load(open('rows.json'))
LITERAL_FIX = {("dark_micro_%s", "lily_pad"): "Tumedad pisikesed vesiroosilehed",
               ("micro_%s", "lily_pad"): "Pisikesed vesiroosilehed"}

def cap(s):
    return s[:1].upper() + s[1:]

def agree(text, plural):
    return re.sub(r"\[([^|\]]*)\|([^\]]*)\]", lambda m: m.group(2) if plural else m.group(1), text)

def render(pat, base):
    t = P[pat]
    if base is None:
        return t
    if (pat, base) in LITERAL_FIX:
        return LITERAL_FIX[(pat, base)]
    vname = mcet.get('block.minecraft.' + base, '')
    n, g, pl = forms(base, vname)
    if t.startswith('~'):
        out = f"{g} {t[1:]}"
    elif '{' in t:
        out = agree(t, pl).replace('{N}', n).replace('{G}', g)
    else:
        sg, _, plf = t.partition('|')
        adj = (plf or sg) if pl else sg
        if adj.endswith('-'):
            # attributive stem: glue it to the base's head noun ("nööbi-" + "pruun seen" -> "pruun nööbiseen")
            pre, _, stem = adj[:-1].rpartition(' ')
            words = n.split(' ')
            out = ' '.join(w for w in [pre] + words[:-1] + [stem + words[-1]] if w)
        else:
            out = f"{adj} {n}"
    return cap(out)

out, missing = {}, []
for k, v, pat, base in rows:
    try:
        out[k] = render(pat, base)
    except KeyError as e:
        missing.append((k, str(e)))
out.update(EXTRA)
for k in en:
    if k.startswith('tag.item.chipped.'):
        b = k.split('.', 3)[3]
        vn = mcet.get('block.minecraft.' + b)
        out[k] = vn if vn else out.get('block.chipped.' + b, en[k])
TEXT = {"text.chipped.craft": "Valmista", "text.chipped.craft_all": "Valmista kõik",
        "text.chipped.horizontal": "Rõhtne", "text.chipped.preview": "Eelvaade", "text.chipped.single": "Üksik",
        "text.chipped.two_by_two": "Kaks korda kaks", "text.chipped.vertical": "Püstine"}
out.update(TEXT)
left = [k for k in en if k not in out]
print('missing forms', missing[:20], len(missing))
print('keys without translation', left[:20], len(left))
extra = [k for k in out if k not in en]
print('extra keys', extra)
res = {k: out[k] for k in en if k in out}
json.dump(res, open('et_ee.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('written', len(res), 'of', len(en))
