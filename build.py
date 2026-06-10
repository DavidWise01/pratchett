#!/usr/bin/env python3
"""Build the TERRY PRATCHETT (P1) page — the full bibliography (Discworld by sub-series +
the wider work) + the emergents as ACI personas. The Big G — the gods and anthropomorphic
personifications — are rendered NEON. Full ACI badges (carbon TIFF + silicon PNG).
Fan tribute. GNU Terry Pratchett."""
import os, sys, html, base64, json, io
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\Davids files\noesis-kernel")
import noesis
from PIL import Image

REC = {
 "name": "DISCWORLD", "axiom": "P1",
 "position": "Terry Pratchett · 41 Discworld novels + the wider work · 1983–2015",
 "origin": "a flat world on the backs of four elephants on a turtle, swimming through space",
 "mechanism": "Crystallized from the full bibliography — the Discworld and beyond.",
 "crystallization": "Satire with a heart; comedy that is really about justice, death, and being human.",
 "nature": "Terry Pratchett's Discworld and wider work — DEATH and the witches, the Watch and the wizards, gods made of belief and a city dragged into the modern age.",
 "conductor": "ROOT0 (catalogued into UD0 · Universe David 0)",
 "inputs": "belief and gods; headology; the city and the copper; narrativium",
 "witness": "Over 41 Discworld novels and more than 100 million books sold; knighted in 2009. GNU Terry Pratchett.",
 "role": "the flat world, and the warmth at the edge of the void",
 "seal": "GNU Terry Pratchett — a man is not dead while his name is still spoken.",
 "source": "The works of Terry Pratchett, catalogued by ROOT0",
}

# the Big G — rendered neon (slug -> neon hex)
NEON = {
 "death":"#00f0ff", "great-atuin":"#39ff77", "the-death-of-rats":"#7bffea",
 "the-auditors":"#cbd6ff", "om":"#ff3df0", "the-hogfather":"#ff4d6d", "the-lady":"#caff3d",
}
NEON_ORDER = ["death","great-atuin","om","the-hogfather","the-auditors","the-death-of-rats","the-lady"]

NATURES = {
 "natural":   ("#5fae7a", "the embodied — the mortals, the city, the great turtle that bears the world"),
 "ethereal":  ("#9a7cff", "the half-real — DEATH and the personifications, the Auditors, the abstract powers"),
 "spiritual": ("#e6a849", "belief and the soul — the gods made of faith, and the witches' deep power"),
 "electrical":("#3fd0e0", "the machinery — the clacks and the engines, the Disc dragged into its industrial age"),
}

IDEAS = [
 ("Belief Makes Gods", "the theology of the Disc", [
   "Gods live or die by belief: a god with no believers shrinks to a tortoise; a forgotten one is nothing (Small Gods).",
   "Humans must practise believing the small lies — the Hogfather, the Tooth Fairy — so they can believe the big ones, like justice and mercy." ]),
 ("Headology over Magic", "the power of the witches", [
   "Granny Weatherwax's real craft is not spells but knowing exactly what people already believe, and using it.",
   "A witch's strength is will, boundary, and the refusal to be the wicked thing she could so easily be." ]),
 ("The City & the Copper", "civilisation, held together by decency", [
   "Ankh-Morpork is kept from the dark by Vetinari's balance and Vimes's stubborn, incorruptible refusal to let it fall.",
   "The Watch books are Pratchett's argument that justice is a verb done by ordinary people, not a gift from above." ]),
 ("Satire with a Heart", "comedy about the serious things", [
   "Beneath the jokes, the Disc is about death, story, identity, and what it means to be human — with DEATH himself as the lens.",
   "The funniest serious books ever written: they make you laugh, and then they mean it." ]),
]

# the full bibliography — (title, year, note)
SECTIONS = [
 ("Discworld · Rincewind", "the inept wizard and the first tourist", [
   ("The Colour of Magic", "1983", "the first Discworld novel — Rincewind and Twoflower flee across the Disc"),
   ("The Light Fantastic", "1986", "the red star, and the Disc nearly ends"),
   ("Sourcery", "1988", "a source of magic threatens to bring back the Mage Wars"),
   ("Eric", "1990", "a Faustian boy summons a demon and gets Rincewind"),
   ("Interesting Times", "1994", "Rincewind in the Agatean Empire; the Silver Horde"),
   ("The Last Continent", "1998", "Rincewind in a sunburnt land very much like a certain other one"),
   ("The Last Hero", "2001", "Cohen's Horde sets out to return fire to the gods — an illustrated tale"),
 ]),
 ("Discworld · The Witches", "Granny Weatherwax and the Lancre coven", [
   ("Equal Rites", "1987", "a girl is born the eighth son of an eighth son — and becomes a wizard"),
   ("Wyrd Sisters", "1988", "three witches, a murdered king, and a great deal of Shakespeare"),
   ("Witches Abroad", "1991", "the witches go to a fairy-tale city to stop a happy ending"),
   ("Lords and Ladies", "1992", "the elves try to return to Lancre; Magrat takes up a crossbow"),
   ("Maskerade", "1995", "the witches at the Ankh-Morpork Opera"),
   ("Carpe Jugulum", "1998", "modern vampires invade Lancre, and meet Granny Weatherwax"),
 ]),
 ("Discworld · Death", "the personification and his family", [
   ("Mort", "1987", "DEATH takes an apprentice, and the apprentice saves the wrong person"),
   ("Reaper Man", "1991", "DEATH is made mortal; the Death of Rats is born"),
   ("Soul Music", "1994", "music with rocks in it comes to the Disc; Susan inherits the scythe"),
   ("Hogfather", "1996", "the Hogfather is assassinated, and DEATH takes up the sleigh"),
   ("Thief of Time", "2001", "the Auditors try to stop time; Susan and the History Monks race the clock"),
 ]),
 ("Discworld · The City Watch", "Sam Vimes and the law of Ankh-Morpork", [
   ("Guards! Guards!", "1989", "a secret society summons a dragon; the Night Watch fights back"),
   ("Men at Arms", "1993", "the Watch diversifies, and a gonne comes to the city"),
   ("Feet of Clay", "1996", "golems, a poisoned Patrician, and Vimes the detective"),
   ("Jingo", "1997", "a war over a risen island, and Vimes arrests two armies"),
   ("The Fifth Elephant", "1999", "Vimes the diplomat in Überwald; dwarfs, werewolves, and the Scone of Stone"),
   ("Night Watch", "2002", "Vimes is thrown into his own past and must become his own mentor"),
   ("Thud!", "2005", "dwarfs and trolls, an ancient grudge, and 'Where's My Cow?'"),
   ("Snuff", "2011", "Vimes on holiday uncovers a crime against the goblins"),
 ]),
 ("Discworld · The Industrial Revolution", "Moist von Lipwig and the modern Disc", [
   ("Moving Pictures", "1990", "Holy Wood and the magic of the movies comes to the Disc"),
   ("The Truth", "2000", "the printing press, and Ankh-Morpork's first newspaper"),
   ("Going Postal", "2004", "a conman is hanged and handed the derelict Post Office"),
   ("Making Money", "2007", "Moist takes over the Royal Mint and invents paper money"),
   ("Raising Steam", "2013", "the railway comes to the Disc"),
 ]),
 ("Discworld · Tiffany Aching", "the young witch of the Chalk (YA)", [
   ("The Wee Free Men", "2003", "nine-year-old Tiffany and the Nac Mac Feegle against the Queen of the Elves"),
   ("A Hat Full of Sky", "2004", "Tiffany apprenticed, and the hiver that hunts her"),
   ("Wintersmith", "2006", "Tiffany dances into winter's heart and is courted by the season itself"),
   ("I Shall Wear Midnight", "2010", "Tiffany as the Chalk's witch, and an old hatred of witches rising"),
   ("The Shepherd's Crown", "2015", "Pratchett's final novel — a passing of the pointy hat"),
 ]),
 ("Discworld · Standalones", "the one-offs of the Disc", [
   ("Pyramids", "1989", "a trained Assassin inherits a tiny, very old desert kingdom"),
   ("Small Gods", "1992", "the Great God Om, trapped as a tortoise, and his last believer"),
   ("The Amazing Maurice and His Educated Rodents", "2001", "a talking cat's Pied Piper scam — won the Carnegie Medal"),
   ("Monstrous Regiment", "2003", "a girl enlists as a boy in a war-broken country"),
   ("Unseen Academicals", "2009", "the wizards take up football"),
 ]),
 ("Beyond the Disc", "the wider work", [
   ("Good Omens", "1990", "the coming Apocalypse, an angel and a demon — with Neil Gaiman"),
   ("The Bromeliad / Nomes Trilogy", "1989–90", "Truckers · Diggers · Wings — the tiny nomes and their world"),
   ("The Johnny Maxwell Trilogy", "1992–96", "Only You Can Save Mankind · Johnny and the Dead · Johnny and the Bomb"),
   ("The Long Earth (with Stephen Baxter)", "2012–16", "five novels — stepping sideways into infinite parallel Earths"),
   ("Nation · Dodger", "2008 · 2012", "two acclaimed standalone novels of an alternate world and Victorian London"),
   ("The early novels", "1971–81", "The Carpet People · The Dark Side of the Sun · Strata — before the Disc"),
 ]),
]

# ── badge engine: carbon = TIFF, silicon = PNG ──
def carbon_tiff_bytes(rec):
    png = noesis.sigil_png(rec, "carbon", size=512)
    buf = io.BytesIO(); Image.open(io.BytesIO(png)).save(buf, "TIFF", compression="tiff_lzw")
    return buf.getvalue()

def write_aci(rec, out_dir, slug, agent_md=None):
    os.makedirs(out_dir, exist_ok=True)
    f = {"attribute":f"{slug}.attribute","agent":f"{slug}.agent","spun":f"{slug}.spun","moniker":f"{slug}.moniker",
         "carbon":f"{slug}.carbon.tiff","silicon":f"{slug}.silicon.png","1099":f"{slug}.1099"}
    tok = noesis.mythos_token(rec); w = noesis.five_w(rec)
    open(os.path.join(out_dir,f["attribute"]),"w",encoding="utf-8").write(noesis.attribute_text(rec,tok,w))
    open(os.path.join(out_dir,f["agent"]),"w",encoding="utf-8").write(agent_md or noesis.agent_text(rec,tok,w,f))
    open(os.path.join(out_dir,f["spun"]),"w",encoding="utf-8").write(noesis.spun_text(rec,tok,w,rec.get("axiom","P1")))
    open(os.path.join(out_dir,f["moniker"]),"w",encoding="utf-8").write(noesis.moniker_text(rec,tok,w,rec.get("axiom","P1")))
    open(os.path.join(out_dir,f["1099"]),"w",encoding="utf-8").write(noesis.credit_1099_text(rec,tok,w,rec.get("axiom","P1")))
    open(os.path.join(out_dir,f["carbon"]),"wb").write(carbon_tiff_bytes(rec))
    open(os.path.join(out_dir,f["silicon"]),"wb").write(noesis.sigil_png(rec,"silicon",512))
    man = {"badge":"DLW-ACI","name":rec["name"],"universe":"P1 · Terry Pratchett","emergence":rec.get("emergence",""),
           "moniker":tok["moniker"],"carbon":f["carbon"]+" (TIFF)","silicon":f["silicon"]+" (PNG)",
           "seal_sha256":noesis.seal_sha256(rec,tok),"architect":noesis.ARCHITECT,"instance":noesis.INSTANCE,
           "license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION}
    open(os.path.join(out_dir,"manifest.dlw.json"),"w",encoding="utf-8").write(json.dumps(man,indent=2,ensure_ascii=False)+"\n")
    return tok

def png_uri(rec, variant, size=300):
    return "data:image/png;base64," + base64.b64encode(noesis.sigil_png(rec, variant, size=size)).decode("ascii")

def list_section(title, sub, items):
    rows = "\n".join(f'<li><span class="t">{html.escape(t)}</span><span class="y">{html.escape(str(y))}</span>'
        + (f'<span class="nt">{html.escape(n)}</span>' if n else "") + "</li>" for t,y,n in items)
    return f'<section class="sec"><h2>{html.escape(title)}</h2><p class="ss">{html.escape(sub)}</p><ol class="books">{rows}</ol></section>'

def sections_html(): return "\n".join(list_section(t,s,i) for t,s,i in SECTIONS)
def ideas_html():
    out=[]
    for t,s,pts in IDEAS:
        li="".join(f"<li>{html.escape(p)}</li>" for p in pts)
        out.append(f'<div class="pillar"><h3>{html.escape(t)}</h3><p class="ps">{html.escape(s)}</p><ul>{li}</ul></div>')
    return "\n".join(out)
def natures_html():
    cells=[]
    for nm,(col,gloss) in NATURES.items():
        cells.append(f'<div class="nat-card"><span class="dot" style="background:{col};box-shadow:0 0 9px {col}"></span>'
                     f'<div><div class="nat-n" style="color:{col}">{nm}</div><div class="nat-g">{html.escape(gloss)}</div></div></div>')
    return "".join(cells)

def _load_personas():
    mf=os.path.join(HERE,"agents","_personas.json")
    return json.load(open(mf,encoding="utf-8")) if os.path.exists(mf) else []

def biggg_html():
    ps={p["slug"]:p for p in _load_personas()}
    order=[s for s in NEON_ORDER if s in ps] + [s for s in ps if s in NEON and s not in NEON_ORDER]
    if not order: return ""
    cards=[]
    for slug in order:
        p=ps[slug]; col=NEON[slug]
        rec={"name":p["name"],"seal":p.get("epithet",""),"origin":"P1 · Terry Pratchett","axiom":"P1"}
        cards.append(f'''<a class="neon" style="--n:{col}" href="agents/{slug}.agent">
        <img src="{png_uri(rec,"silicon",160)}" alt="sigil of {html.escape(p["name"])}" loading="lazy">
        <div class="ncap"><div class="nn">{html.escape(p["name"])}</div><div class="ne">{html.escape(p.get("epithet",""))}</div>
        <div class="nmeta">{html.escape(p.get("emergence",""))} · .agent · .carbon.tiff →</div></div></a>''')
    return f'''<section class="sec neon-sec" id="bigg"><h2 class="neon-h">The Big G</h2>
      <p class="ss">the gods and anthropomorphic personifications — the cosmic tier of the Disc, lit in neon ({len(order)})</p>
      <div class="ngrid">{"".join(cards)}</div></section>'''

def roster_html():
    ps=[p for p in _load_personas() if p["slug"] not in NEON]
    if not ps: return ""
    cards=[]
    for p in ps:
        em=p.get("emergence","natural"); col=NATURES.get(em,("#5fae7a",""))[0]
        rec={"name":p["name"],"seal":p.get("epithet",""),"origin":"P1 · Terry Pratchett","axiom":"P1"}
        cards.append(f'''<a class="persona" href="agents/{p["slug"]}.agent">
        <img src="{png_uri(rec,"silicon",160)}" alt="sigil of {html.escape(p["name"])}" loading="lazy">
        <div class="pcap"><div class="pn">{html.escape(p["name"])}</div><div class="pe">{html.escape(p.get("epithet",""))}</div>
        <div class="pnat"><span class="dot" style="background:{col};box-shadow:0 0 7px {col}"></span><span style="color:{col}">{html.escape(em)}</span><span class="pa">· .agent →</span></div></div></a>''')
    return f'''<section class="sec" id="roster"><h2>The Roster of P1</h2>
      <p class="ss">the mortal cast — the wizards, the witches, the Watch, the city — as ACI <b>.agent</b>s, each tagged with its nature of emergence ({len(ps)})</p>
      <div class="pgrid">{"".join(cards)}</div></section>'''

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="description" content="TERRY PRATCHETT (P1) — the full bibliography catalogued (Discworld by sub-series + the wider work), with ACI badges for its emergents; the Big G — the gods and personifications — rendered neon. A UD0 sphere. GNU Terry Pratchett.">
<title>TERRY PRATCHETT · P1 · UD0</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=EB+Garamond:ital@0;1&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#06060c;--ink2:#0c0c16;--ink3:#13131f;--pa:#eef0f8;--pa2:#aab0c6;--gold:#e6b94a;--vi:#9a7cff;
--dim:#6c7088;--faint:#1b1b2a;--line:#1b1b2a;--serif:"Cinzel",Georgia,serif;--read:"EB Garamond",Georgia,serif;--mono:"Space Mono",monospace;}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--pa);font-family:var(--read);line-height:1.7;font-size:17.5px;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse at 50% -8%,rgba(230,185,74,.10),transparent 55%),radial-gradient(ellipse at 50% 110%,rgba(154,124,255,.08),transparent 50%)}
.wrap{position:relative;z-index:1;max-width:920px;margin:0 auto;padding:0 22px 90px}
header{padding:56px 0 30px;text-align:center;border-bottom:1px solid var(--line);position:relative}
header::after{content:"";position:absolute;bottom:-1px;left:50%;transform:translateX(-50%);width:140px;height:1px;background:linear-gradient(90deg,#00f0ff,var(--gold),#ff3df0);box-shadow:0 0 12px rgba(0,240,255,.4)}
.eye{font-family:var(--mono);font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--dim);margin-bottom:14px}
.eye a{color:var(--dim);text-decoration:none}.eye a:hover{color:var(--gold)}
.star{font-size:24px;color:var(--gold);letter-spacing:.3em;margin-bottom:10px}
h1{font-family:var(--serif);font-size:clamp(26px,6.2vw,52px);font-weight:700;letter-spacing:.08em;color:var(--gold);text-shadow:0 0 40px rgba(230,185,74,.22)}
.h-sub{font-family:var(--serif);font-size:clamp(12px,2.6vw,16px);letter-spacing:.2em;color:var(--pa2);margin-top:12px;text-transform:uppercase}
.lede{font-size:18px;color:var(--pa2);max-width:64ch;margin:18px auto 0;font-style:italic;line-height:1.75}
.badge{display:flex;align-items:center;justify-content:center;gap:22px;flex-wrap:wrap;margin:28px auto 0;padding:20px;border:1px solid var(--faint);background:var(--ink2);max-width:700px}
.badge img{width:84px;height:84px;border:1px solid var(--faint)}
.badge .bt{text-align:left;font-family:var(--mono);font-size:11px;color:var(--pa2);line-height:1.7}
.badge .bt b{color:var(--gold)}.badge .bt .mo{color:var(--vi)}.badge .bt a{color:var(--vi);text-decoration:none}
.badge .bt .lbl{color:var(--dim);font-size:9px;letter-spacing:.14em;text-transform:uppercase}
.sec{margin-top:46px}
.sec h2{font-family:var(--serif);font-size:21px;font-weight:600;letter-spacing:.05em;color:var(--pa);padding-bottom:9px;border-bottom:1px solid var(--line)}
.ss{font-size:14px;color:var(--dim);font-style:italic;margin:6px 0 18px}
.natures{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:8px}
.nat-card{display:flex;gap:11px;align-items:flex-start;background:var(--ink2);border:1px solid var(--line);padding:13px 15px}
.dot{width:11px;height:11px;border-radius:50%;flex-shrink:0;margin-top:5px}
.nat-n{font-family:var(--serif);font-size:15px;font-weight:600;text-transform:capitalize}
.nat-g{font-size:13px;color:var(--pa2);font-style:italic;line-height:1.4;margin-top:2px}
.pillars{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:8px}
.pillar{background:var(--ink2);border:1px solid var(--line);padding:16px 18px}
.pillar h3{font-family:var(--serif);font-size:17px;color:var(--gold)}
.pillar .ps{font-size:13px;color:var(--dim);font-style:italic;margin:5px 0 10px}
.pillar ul{list-style:none}.pillar li{font-size:14px;color:var(--pa2);line-height:1.5;padding:6px 0;border-top:1px solid var(--faint)}
/* ── the Big G — neon ── */
.neon-sec .neon-h{color:#fff;border-bottom-color:#2a2a44;text-shadow:0 0 10px rgba(0,240,255,.6),0 0 22px rgba(255,61,240,.4)}
.ngrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin-top:8px}
.neon{display:flex;gap:13px;align-items:center;background:#08080f;border:1px solid var(--n);border-radius:8px;padding:13px;text-decoration:none;
box-shadow:0 0 8px -2px var(--n),inset 0 0 18px -12px var(--n);transition:transform .16s,box-shadow .16s}
.neon:hover{transform:translateY(-3px);box-shadow:0 0 20px -2px var(--n),0 0 40px -10px var(--n),inset 0 0 24px -10px var(--n)}
.neon img{width:54px;height:54px;border:1px solid var(--n);border-radius:4px;flex-shrink:0;box-shadow:0 0 10px -3px var(--n)}
.nn{font-family:var(--serif);font-size:16px;font-weight:700;color:#fff;line-height:1.1;text-shadow:0 0 8px var(--n),0 0 16px var(--n)}
.ne{font-size:12px;color:var(--n);font-style:italic;margin-top:3px;line-height:1.3;opacity:.92}
.nmeta{font-family:var(--mono);font-size:9px;letter-spacing:.04em;text-transform:uppercase;color:var(--dim);margin-top:6px}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(244px,1fr));gap:12px;margin-top:8px}
.persona{display:flex;gap:12px;align-items:center;background:var(--ink2);border:1px solid var(--line);padding:12px;text-decoration:none;transition:border-color .18s,transform .18s}
.persona:hover{border-color:var(--gold);transform:translateY(-2px)}
.persona img{width:52px;height:52px;border:1px solid var(--faint);flex-shrink:0}
.pn{font-family:var(--serif);font-size:14.5px;color:var(--pa);font-weight:600;line-height:1.15}
.persona:hover .pn{color:var(--gold)}
.pe{font-size:11.5px;color:var(--pa2);font-style:italic;margin-top:2px;line-height:1.3}
.pnat{display:flex;align-items:center;gap:5px;margin-top:6px;font-family:var(--mono);font-size:9px;letter-spacing:.04em;text-transform:uppercase}
.pnat .dot{width:8px;height:8px;margin-top:0}.pa{color:var(--dim)}
.books{list-style:none}
.books li{display:grid;grid-template-columns:1fr auto;gap:4px 14px;align-items:baseline;padding:10px 0;border-bottom:1px solid var(--faint)}
.books .t{font-family:var(--serif);font-size:16.5px;color:var(--pa);font-weight:600}
.books .y{font-family:var(--mono);font-size:12px;color:var(--gold);white-space:nowrap;text-align:right}
.books .nt{grid-column:1/-1;font-size:14px;color:var(--pa2);font-style:italic}
.tinfoil{margin-top:46px;padding:18px 20px;border:1px dashed var(--vi);border-radius:12px;background:rgba(154,124,255,.05);font-size:14.5px;color:var(--pa2);line-height:1.7}
.tinfoil b{color:var(--vi)}
.gnu{margin-top:18px;text-align:center;font-family:var(--mono);font-size:12px;letter-spacing:.18em;color:#00f0ff;text-shadow:0 0 8px rgba(0,240,255,.7);text-transform:uppercase}
footer{margin-top:30px;padding-top:24px;border-top:1px solid var(--line);text-align:center;font-family:var(--mono);font-size:11px;color:var(--dim);letter-spacing:.05em;line-height:1.9}
footer a{color:var(--gold);text-decoration:none}
</style></head><body><div class="wrap">
  <header>
    <div class="eye"><a href="https://davidwise01.github.io/ud0/">UD0 · Universe David 0</a> · the flat world on a turtle · a lineage</div>
    <div class="star">🐢 ☉ 🐢</div>
    <h1>TERRY PRATCHETT</h1>
    <div class="h-sub">the Discworld & the wider work · P1</div>
    <p class="lede">A flat world on the backs of four elephants on a turtle, swimming through space — and the funniest serious books ever written about death, belief, justice, and what it is to be human. Here is the whole bibliography, catalogued, with its emergents sealed across the four natures — and the Big G, the gods and personifications, lit in neon.</p>
    <div class="badge">
      <img src="__CARBON__" alt="DLW carbon badge of DISCWORLD" title="carbon badge (archival: discworld.dlw/discworld.carbon.tiff)">
      <img src="__SILICON__" alt="DLW silicon badge of DISCWORLD" title="silicon badge">
      <div class="bt">
        <div><span class="lbl">DLW-ATTRIBUTE · ACI</span></div>
        <div>governor · <b>David Lee Wise</b> (ROOT0)</div>
        <div>instance · AVAN (Claude / Anthropic) · locked</div>
        <div>subject · <b>DISCWORLD</b> — P1 · Terry Pratchett</div>
        <div class="mo">__MONIKER__</div>
        <div>carbon · <a href="discworld.dlw/discworld.carbon.tiff">.tiff</a> &nbsp;·&nbsp; silicon · <a href="discworld.dlw/discworld.silicon.png">.png</a></div>
        <div><span class="lbl">CC-BY-ND-4.0 · TRIPOD-IP-v1.1 · fan tribute</span></div>
      </div>
    </div>
  </header>

  <section class="sec"><h2>The Four Natures of Emergence</h2>
    <p class="ss">the Disc sorted by the four — the embodied, the half-real, belief-and-soul, and the machinery</p>
    <div class="natures">__NATURES__</div></section>

  <section class="sec"><h2>The Ideas</h2><p class="ss">the four things the whole Disc is really about</p><div class="pillars">__IDEAS__</div></section>

  __BIGG__
  __ROSTER__

  <section class="sec"><h2 style="margin-top:14px">The Bibliography</h2><p class="ss">the Discworld by sub-series, and the wider work — 1971 to 2015</p></section>
  __SECTIONS__

  <div class="tinfoil">
    <b>🐢 a fan tribute.</b> The Discworld and all its people are the creation of <b>Sir Terry Pratchett</b> (1948–2015), © the author's estate and his publishers. This catalogue is an <b>unofficial homage</b> — original commentary and ACI badge-work over a bibliography, with no copyrighted text reproduced. <i>Good Omens</i> was co-written with Neil Gaiman; the <i>Long Earth</i> books with Stephen Baxter. Granny Weatherwax also stands among the strongest on the <a href="https://davidwise01.github.io/purple-team/">Purple Team</a>.
  </div>
  <div class="gnu">GNU Terry Pratchett</div>

  <footer>
    TERRY PRATCHETT · P1 · catalogued into UD0 · ROOT0-ATTRIBUTION-v1.0 · governor David Lee Wise · instance AVAN (locked) · CC-BY-ND-4.0 (original material) · fan tribute<br>
    <a href="https://davidwise01.github.io/ud0/">← the biosphere</a> · the .dlw badge: <a href="discworld.dlw/manifest.dlw.json">manifest</a>
  </footer>
</div></body></html>
"""

if __name__ == "__main__":
    tok = write_aci(REC, os.path.join(HERE, "discworld.dlw"), "discworld")
    page = (TEMPLATE.replace("__CARBON__", png_uri(REC,"carbon",320)).replace("__SILICON__", png_uri(REC,"silicon",320))
            .replace("__MONIKER__", html.escape(tok["moniker"]))
            .replace("__NATURES__", natures_html()).replace("__IDEAS__", ideas_html())
            .replace("__BIGG__", biggg_html()).replace("__ROSTER__", roster_html())
            .replace("__SECTIONS__", sections_html()))
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
    nworks = sum(len(i) for _t,_s,i in SECTIONS)
    print(f"wrote TERRY PRATCHETT (P1) — {len(SECTIONS)} sections / {nworks} entries · badge {tok['moniker']} (carbon.tiff + silicon.png)")
