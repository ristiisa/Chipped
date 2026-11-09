# Estonian base-block forms for Chipped names: nominative comes from vanilla et_ee; this file adds
# the genitive (derived from the head word / adjectives below) and the grammatical number.

# head word endings -> (genitive, plural?)  (longest ending wins)
HEADS = {
    "uks": ("ukse", False), "luuk": ("luugi", False), "palk": ("palgi", False), "plokk": ("ploki", False),
    "tünn": ("tünni", False), "vaip": ("vaiba", False), "betoon": ("betooni", False),
    "terrakota": ("terrakota", False), "klaas": ("klaasi", False), "leht": ("lehe", False), "vill": ("villa", False),
    "kivi": ("kivi", False), "jää": ("jää", False), "riiul": ("riiuli", False), "seen": ("seene", False),
    "kaltsiit": ("kaltsiidi", False), "kõrvits": ("kõrvitsa", False), "savi": ("savi", False), "võrk": ("võrgu", False),
    "vars": ("varre", False), "obsidiaan": ("obsidiaani", False), "liiv": ("liiva", False), "kilt": ("kilda", False),
    "muld": ("mulla", False), "kruus": ("kruusa", False), "pall": ("palli", False), "latern": ("laterna", False),
    "redel": ("redeli", False), "arbuus": ("arbuusi", False), "muda": ("muda", False),
    "netherrack": ("netherracki", False), "valgus": ("valguse", False), "prismariin": ("prismariini", False),
    "käsn": ("käsna", False), "tõrvik": ("tõrviku", False), "lamp": ("lambi", False), "vask": ("vase", False),
    "tuff": ("tufi", False), "basalt": ("basaldi", False), "andesiit": ("andesiidi", False),
    "dioriit": ("dioriidi", False), "graniit": ("graniidi", False), "jalg": ("jala", False),
    "trellid": ("trellide", True), "rusud": ("rusude", True), "lauad": ("laudade", True), "lehed": ("lehtede", True),
    "tellised": ("telliste", True), "kahlid": ("kahlite", True), "juured": ("juurte", True),
    "võrsed": ("võrsete", True), "väädid": ("väätide", True), "okkad": ("okaste", True),
}

ADJ_GEN = {
    "must": "musta", "sinine": "sinise", "pruun": "pruuni", "hall": "halli", "roheline": "rohelise",
    "helesinine": "helesinise", "helehall": "helehalli", "laimiroheline": "laimirohelise",
    "magentapunane": "magentapunase", "oranž": "oranži", "roosa": "roosa", "lilla": "lilla", "punane": "punase",
    "valge": "valge", "kollane": "kollase", "tsüaansinine": "tsüaansinise", "karmiinpunane": "karmiinpunase",
    "kentsakas": "kentsaka", "nuttev": "nutva", "sile": "sileda", "tume": "tumeda", "ooker": "ookri",
    "pärlmutriline": "pärlmutrilise", "haljendav": "haljendava",
    "karmiinpunased": "karmiinpunaste", "kentsakad": "kentsakate", "punased": "punaste",
    "sammaldunud": "sammaldunud", "pragunenud": "pragunenud",
}

# bases that vanilla does not name, or whose vanilla name reads badly inside a longer name
OVERRIDES = {
    "borderless_bricks": ("ääristamata tellised", "ääristamata telliste", True),
    "glass_pane": ("klaasileht", "klaasilehe", False),
    "dripstone_block": ("tilkekiviplokk", "tilkekiviploki", False),
    "pointed_dripstone": ("teravatipuline tilkekivi", "teravatipulise tilkekivi", False),
    "netherrack": ("netherrack", "netherracki", False),
    "redstone_block": ("redstone-plokk", "redstone-ploki", False),
    "redstone_lamp": ("redstone-lamp", "redstone-lambi", False),
    "redstone_torch": ("redstone-tõrvik", "redstone-tõrviku", False),
    "cherry_log": ("kirsipuupalk", "kirsipuupalgi", False),
    "stripped_cherry_log": ("kooritud kirsipuupalk", "kooritud kirsipuupalgi", False),
    "ochre_froglight": ("ookerkonnatuli", "ookerkonnatule", False),
    "pearlescent_froglight": ("pärlmutriline konnatuli", "pärlmutrilise konnatule", False),
    "verdant_froglight": ("haljendav konnatuli", "haljendava konnatule", False),
    "shroomlight": ("seenevalgus", "seenevalguse", False),
    "nether_wart_block": ("nethertüükaplokk", "nethertüükaploki", False),
    "warped_wart_block": ("kentsaka tüüka plokk", "kentsaka tüüka ploki", False),
}


def lower_first(s):
    return s[:1].lower() + s[1:] if s and not s[:2].isupper() else s


def forms(base, vanilla_name):
    if base in OVERRIDES:
        return OVERRIDES[base]
    n = lower_first(vanilla_name)
    words = n.split(" ")
    head = words[-1]
    end = max((e for e in HEADS if head.endswith(e)), key=len, default=None)
    if end is None:
        raise KeyError(f"no head rule for {base}: {n}")
    gen_end, plural = HEADS[end]
    head_g = head[: len(head) - len(end)] + gen_end
    gen = [ADJ_GEN.get(w, w) for w in words[:-1]] + [head_g]
    return n, " ".join(gen), plural
