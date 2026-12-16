"""Build jakpotvin.com. Run from this folder: python build.py data/counts.json data/calculator.html (needs Pillow)."""
import hashlib, html, json, re, shutil, sys, pathlib

import sitetext
import texts

COUNTS, CALC = sys.argv[1], sys.argv[2]
OUT = pathlib.Path(__file__).parent / "site"


def asset_v(rel):
    """A site file's address suffix: ?v= and the first 10 hex digits of its SHA-256. The address changes whenever the
    file does, so a page never runs with an older copy a browser kept (GitHub Pages lets browsers keep files 10 minutes)."""
    return "?v=" + hashlib.sha256((OUT / rel).read_bytes()).hexdigest()[:10]


SUBJECTS = [("s-philosophy", "Philosophy and religion"), ("s-psychology", "Psychology"), ("s-sociology", "Sociology"),
            ("s-politics", "Political science and law"), ("s-economics", "Economics"), ("s-warfare", "War, strategy and defense"),
            ("s-physics", "Physics and chemistry"), ("s-biology", "Biology and medicine"), ("s-tech", "Technology and AI"), ("s-future", "The future")]

# ---------------------------------------------------------------- the words, from site-text.txt (Jak edits that file)
SECTIONS = (["name", "page description", "tagline", "bio", "first screen links", "scroll cue", "writing intro", "writing note"]
            + [f"room note: {t}" for _, t in SUBJECTS]
            + ["research line", "atoms heading", "atoms plate note", "atoms lede", "atoms text", "atoms links", "featured heading", "projects count", "other software heading",
               "other software text", "other software link", "areas", "contact text", "contact line", "footer", "page not found"])
OPTIONAL = ["featured projects", "research papers"]  # may be empty: nothing about them shows on the site until they have an item
TEXT_FILE = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else pathlib.Path(__file__).parent / "site-text.txt"
try:
    TEXT = sitetext.load(TEXT_FILE, SECTIONS, optional=OPTIONAL)
    FEATURED = [sitetext.split_item(p) for p in TEXT[sitetext.key("featured projects")]]
    ATOMS_LINKS = [sitetext.split_item(p) for p in TEXT[sitetext.key("atoms links")]]
    AREAS = [sitetext.split_item(p) for p in TEXT[sitetext.key("areas")]]
    PAPERS = sitetext.papers(TEXT_FILE)  # the Research section, and its menu link, show once there is one
    COUNT = re.match(r"^(\d+)(\+?)\s+(.+)$", " ".join(TEXT["projects count"]))
    if not COUNT:
        raise sitetext.SiteTextError("site-text.txt: [projects count] must start with a number, for example: 80+ projects")
except sitetext.SiteTextError as e:
    print(e, file=sys.stderr)
    sys.exit(2)

# ---------------------------------------------------------------- essays and papers: texts/<name>.md, its PDF beside it
TEXTS_DIR = pathlib.Path(sys.argv[4]) if len(sys.argv) > 4 else pathlib.Path(__file__).parent / "texts"
TEXTS = []  # each: slug (the file name), meta (its header), body (HTML), folder (essays or research: its address)
for _src in sorted(TEXTS_DIR.glob("*.md")):
    try:
        _meta, _body = texts.parse(_src.read_text(encoding="utf-8-sig"))  # Notepad may save "UTF-8 with BOM"
    except texts.TextError as e:
        print(f"{_src.name}: {e}", file=sys.stderr)
        sys.exit(2)
    if _meta["place"] != "research" and _meta["place"] not in dict(SUBJECTS):
        print(f"{_src.name}: place is research or a room: {', '.join(a for a, _ in SUBJECTS)}", file=sys.stderr)
        sys.exit(2)
    if "also" in _meta and _meta["also"] not in dict(SUBJECTS):
        print(f"{_src.name}: also names one more room to list it in: {', '.join(a for a, _ in SUBJECTS)}", file=sys.stderr)
        sys.exit(2)
    if not (TEXTS_DIR / _meta["pdf"]).is_file():
        print(f"{_src.name}: its PDF, {_meta['pdf']}, is not beside it in {TEXTS_DIR.name}/", file=sys.stderr)
        sys.exit(2)
    for _fig in re.findall(r'<img src="([^"]+)"', _body):  # a figure's picture sits beside the source
        if not (TEXTS_DIR / _fig).is_file():
            print(f"{_src.name}: its figure, {_fig}, is not beside it in {TEXTS_DIR.name}/", file=sys.stderr)
            sys.exit(2)
        from PIL import Image  # noqa: E402 (Pillow, as for the plates below)
        with Image.open(TEXTS_DIR / _fig) as _im:  # its size, so the page does not jump as it loads
            _body = re.sub(f'(<img src="{re.escape(_fig)}" alt="[^"]*")>',
                           f'\\1 width="{_im.width}" height="{_im.height}" loading="lazy">', _body, count=1)
    TEXTS.append({"slug": _src.stem, "meta": _meta, "body": _body,
                  "folder": "research" if _meta["place"] == "research" else "essays"})
# newest first; on the same day, research proposals and other papers before method notes; then by name
TEXTS.sort(key=lambda t: t["slug"])
TEXTS.sort(key=lambda t: t["meta"]["kind"].startswith("Method note"))
TEXTS.sort(key=lambda t: t["meta"]["published"], reverse=True)
# a research text heads the Papers list (its title links to its page, then the PDF); an essay is listed in its room
def doi_url(meta):
    return f"https://doi.org/{meta['doi']}" if "doi" in meta else None


PAPERS = [{"title": f"[{t['meta']['title']}](research/{t['slug']}/)", "status": t["meta"]["kind"], "summary": t["meta"]["summary"],
           "links": [f"PDF: [{t['meta']['pdf']}](research/{t['slug']}/{t['meta']['pdf']})"]
                    + ([f"DOI: [{doi_url(t['meta'])}]({doi_url(t['meta'])})"] if "doi" in t["meta"] else [])}
          for t in TEXTS if t["folder"] == "research"] + PAPERS
ESSAYS = {}  # room anchor: the texts listed in that room (an essay in its own room; any text in its also room)
for _t in TEXTS:
    for _room in ([_t["meta"]["place"]] if _t["folder"] == "essays" else []) + ([_t["meta"]["also"]] if "also" in _t["meta"] else []):
        ESSAYS.setdefault(_room, []).append(_t)
ROOM_SHOWN = 3  # a room on the home page lists its newest three texts; a room with more links to a page that lists all
FULL_ROOMS = {_a for _a, _ts in ESSAYS.items() if len(_ts) > ROOM_SHOWN}


def room_address(anchor):
    """A full room's page, from the site's root: rooms/<its anchor without the s->/."""
    return f"rooms/{anchor.removeprefix('s-')}/"


SITE_URL = "https://jakpotvin.com/"  # the live address; canonical links, the sitemap and link previews use it
CARD = "assets/card.jpg"  # the picture link previews show (texts, LinkedIn, Slack); written by make_card() below
NAME = " ".join(TEXT["name"])


def social(title, url, description=None, og_type="website"):
    """Head tags that give a page its address and its link preview card."""
    t, d = html.escape(title), html.escape(description or " ".join(TEXT["page description"]))
    return (f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="{og_type}">\n'
            f'<meta property="og:site_name" content="{html.escape(NAME)}">\n'
            f'<meta property="og:title" content="{t}">\n'
            f'<meta property="og:description" content="{d}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{SITE_URL}{CARD}">\n'
            f'<meta property="og:image:width" content="1200">\n'
            f'<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{{CARD_ALT}}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n')


def one(name, root=""):
    """A section's text as one line of HTML."""
    return sitetext.inline(" ".join(TEXT[sitetext.key(name)]), root)


def link_item(title, desc, plain_cls):
    """<li> for a list item; a title written as [words](address) becomes the link."""
    m = sitetext.LINK.fullmatch(title)
    if m:
        return (f'<li><a class="t" href="{html.escape(m.group(2))}">{html.escape(m.group(1), quote=False)}</a>'
                f'<span class="d">{sitetext.inline(desc)}</span></li>')
    return f'<li><span class="t">{sitetext.inline(title)}</span><span class="{plain_cls}">{sitetext.inline(desc)}</span></li>'
DRAFT = ""  # preview banner text; when empty, no banner is written

MOTION = """<script>{const ps=document.querySelectorAll('figure.plate');
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}},{threshold:.2});
ps.forEach(p=>{p.classList.add('settle');io.observe(p)})}}</script>"""


# the site menu, the same on every page; Research once there is a paper
MENU = [("Writing", "writing")] + ([("Research", "research")] if PAPERS else []) + [("Projects", "projects"), ("Contact", "contact")]


def page(title, root, current, body, script="", home=False, url=None, head="", noindex=False, description=None, og_type="website"):
    links = "".join(f'<a href="{root}index.html#{k}"{" aria-current=page" if k == current else ""}>{t}</a>' for t, k in MENU)
    banner = f'<div class="draft"><div class="wrap">{DRAFT}</div></div>\n' if DRAFT else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(description or " ".join(TEXT["page description"]))}">
{social(title, url, description, og_type).replace("{CARD_ALT}", CARD_ALT) if url else ""}{'<meta name="robots" content="noindex">' + chr(10) if noindex else ""}{head}{ME_LINKS}<link rel="stylesheet" href="{root}assets/fonts/fonts.css{asset_v("assets/fonts/fonts.css")}">
<link rel="stylesheet" href="{root}assets/site.css{asset_v("assets/site.css")}">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{root}favicon.ico" sizes="32x32">
</head>
<body{' class="home"' if home else ""}>
{banner}<div class="wrap">
<header class="top"><a class="name" href="{root}index.html">Jak Potvin</a><nav aria-label="Site">{links}</nav></header>
{body}
<footer>{one("footer", root)}</footer>
</div>
{MOTION}
{script}{'<script src="assets/home.js' + asset_v("assets/home.js") + '" defer></script>' if home else ""}
</body>
</html>
"""


def plate(no, src, alt, caption, cls="", ratio=None, pos="50% 50%"):
    if src is None:
        return (f'<figure class="plate pending"><div class="frame" style="aspect-ratio:{ratio}"><span>Image to come</span></div>'
                f'<figcaption><span>{caption}</span></figcaption></figure>')
    style = f' style="aspect-ratio:{ratio}"' if ratio else ""
    img = (f'<img src="{src}" alt="{html.escape(alt)}"{"" if no == "I" else " loading=lazy"}'
           f'{f" style=\"height:100%;object-fit:cover;object-position:{pos}\"" if ratio else ""}>')
    return (f'<figure class="plate {cls}"><div class="frame"{style}>{img}</div>'
            f'<figcaption><span>{caption}</span></figcaption></figure>')


# The atoms page's drawing: an engraved-style silicon surface, two carbon pairs placed between the rows.
W, H = 640, 440
cells = []
for r in range(5):
    y = 52 + r * 84
    for c in range(13):
        x = 26 + c * 49
        cells.append(f'<line x1="{x}" y1="{y - 12}" x2="{x}" y2="{y + 12}" stroke="currentColor" stroke-width="3.2" opacity=".55"/>')
        for dy in (-14, 14):
            cells.append(f'<g transform="translate({x} {y + dy})"><circle r="12.5" fill="var(--paper)"/>'
                         f'<circle r="12.5" fill="url(#hatch)"/><circle r="12.5" fill="url(#lit)"/>'
                         f'<circle r="12.5" fill="none" stroke="currentColor" stroke-width="1"/></g>')
carbon = []
for x in (26 + 4 * 49, 26 + 5 * 49):
    y = 52 + 84 + 42
    carbon.append(f'<g><circle cx="{x}" cy="{y}" r="24" fill="var(--teal)" opacity=".13"/>'
                  f'<line x1="{x}" y1="{y - 10}" x2="{x}" y2="{y + 10}" stroke="var(--teal)" stroke-width="4"/>'
                  f'<circle cx="{x}" cy="{y - 10}" r="9" fill="var(--teal)"/><circle cx="{x}" cy="{y + 10}" r="9" fill="var(--teal)"/>'
                  f'<circle cx="{x - 3}" cy="{y - 13}" r="3" fill="var(--paper)" opacity=".7"/><circle cx="{x - 3}" cy="{y + 7}" r="3" fill="var(--paper)" opacity=".7"/></g>')
lattice = f"""<svg viewBox="0 0 {W} {H}" role="img" aria-label="Drawing of rows of paired silicon atoms seen from above, with two pairs of carbon atoms in teal placed in the trough between two rows." style="color:var(--ink);background:var(--paper)">
<defs><pattern id="hatch" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><line x1="0" y1="0" x2="0" y2="4" stroke="currentColor" stroke-width="1.1" opacity=".55"/></pattern>
<radialGradient id="lit" cx="34%" cy="30%" r="72%"><stop offset="0" stop-color="var(--paper)"/><stop offset=".45" stop-color="var(--paper)" stop-opacity=".92"/><stop offset="1" stop-color="var(--paper)" stop-opacity="0"/></radialGradient></defs>
{''.join(cells)}{''.join(carbon)}</svg>"""

LATTICE_CAPTION = 'The top layer of a silicon crystal, drawn for this site: rows of paired silicon atoms, with two carbon pairs (teal) placed between the rows.'

# ---------------------------------------------------------------- home: the plates
OUT_IMG = pathlib.Path(__file__).parent / "site" / "assets" / "img"
PLATES = [  # chronological by what is shown; (no, file, alt, year, what, subject, anchor, credit, column, grow, pos): column and grow are set below
 ("", "rembrandt-aristotle.jpg", "Aristotle, in a broad black hat and a dark robe with wide white sleeves and a heavy gold chain, rests his hand on a marble bust of Homer.", "c. 335 BC", "Aristotle founds the Lyceum in Athens", "Philosophy and religion", "#s-philosophy", "Rembrandt van Rijn, Aristotle with a Bust of Homer, 1653. The Metropolitan Museum of Art, New York.", 0, 0, "55% 18%"),
 ("", "alexander-mosaic.jpg", "Mosaic of Alexander the Great charging bareheaded on his horse Bucephalus, wide-eyed, a long spear in his hand and a Gorgon's face on his breastplate.", "333 BC", "Alexander defeats the Persian king Darius at Issus", "War, strategy and defense", "#s-warfare", "The Alexander Mosaic (detail), from the House of the Faun, Pompeii, c. 100 BC. National Archaeological Museum, Naples. Photograph by Gary Todd.", 0, 0, "52% 40%"),
 ("", "antikythera.jpg", "Three corroded green bronze fragments of an ancient geared machine, mounted on clear stands in a dark museum case.", "c. 100 BC", "Greek gears model the motions of the Sun and Moon", "Technology and AI", "#s-tech", "The Antikythera mechanism, bronze, c. 100 BC. National Archaeological Museum, Athens. Photograph by Peulle, licensed CC BY-SA 4.0.", 0, 0, "50% 45%"),
 ("", "death-of-caesar.jpg", "Senators in white togas raise daggers as Caesar, in a red cloak, sinks to the marble floor; others flee across the hall beneath a tall statue.", "44 BC", "Caesar is assassinated on the Ides of March", "Political science and law", "#s-politics", "Vincenzo Camuccini, The Death of Caesar, 1804 to 1805. Galleria Nazionale d&rsquo;Arte Moderna, Rome. Photograph by Daderot.", 0, 0, "40% 62%"),
 ("", "botticelli-augustine.jpg", "Saint Augustine at his desk, one hand on his chest, looking up from his books toward a light, with a clock and an armillary sphere on the shelf behind him.", "c. 400", "Augustine writes the Confessions", "Philosophy and religion", "#s-philosophy", "Sandro Botticelli, Saint Augustine in His Study, fresco, 1480. Church of Ognissanti, Florence.", 0, 0, "50% 30%"),
 ("", "magna-carta.jpg", "The Magna Carta of 1215: a sheet of parchment densely written in medieval Latin.", "1215", "King John seals Magna Carta at Runnymede", "Political science and law", "#s-politics", "Magna Carta, 1215. Cotton MS Augustus II.106, British Library, London.", 0, 0, "50% 40%"),
 ("", "bosch-cure-of-folly.jpg", "In a round landscape framed by gold lettering, a surgeon in a funnel hat cuts into the head of a seated man, watched by a monk with a jug and a nun with a book balanced on her head.", "c. 1501", "A quack cuts out the stone of madness", "Psychology", "#s-psychology", "Workshop or follower of Hieronymus Bosch, The Cure of Folly (The Extraction of the Stone of Madness), c. 1501 to 1505. Museo del Prado, Madrid.", 0, 0, "50% 50%"),
 ("", "massys-moneylender.jpg", "A moneylender in a fur-collared coat weighs coins on a small balance while his wife, turning the pages of an illuminated book, looks over at the money; a round mirror on the table reflects a window.", "1514", "A moneylender weighs coins as his wife looks on", "Economics", "#s-economics", "Quentin Massys, The Moneylender and His Wife, 1514. Louvre, Paris.", 0, 0, "50% 60%"),
 ("", "bruegel-harvesters.jpg", "Peasants in a golden wheat field at harvest: some cut and bind the grain, others rest and eat together under a pear tree.", "1565", "Bruegel paints a village at harvest time", "Sociology", "#s-sociology", "Pieter Bruegel the Elder, The Harvesters, 1565. The Metropolitan Museum of Art, New York.", 0, 0, "55% 60%"),
 ("", "rembrandt-anatomy-lesson.jpg", "Dr Tulp, in a black hat, lifts the muscles of a dead man's forearm with forceps while seven surgeons in white ruffs lean in to watch.", "1632", "Dr Tulp shows Amsterdam's surgeons the muscles of the arm", "Biology and medicine", "#s-biology", "Rembrandt van Rijn, The Anatomy Lesson of Dr Nicolaes Tulp, 1632. Mauritshuis, The Hague.", 0, 0, "60% 42%"),
 ("", "ter-borch-munster.jpg", "In a dark wood-panelled hall, delegates in black crowd around a table covered in green cloth; several raise their right hands to swear to the treaty.", "1648", "Spain and the Dutch Republic swear to the Peace of Münster", "Political science and law", "#s-politics", "Gerard ter Borch, The Ratification of the Treaty of Münster, 1648. The National Gallery, London.", 0, 0, "45% 55%"),
 ("", "newton-prism.jpg", "In a dark room a beam of sunlight passes through a glass prism on a stand and spreads across a white screen, while Newton watches and a second man stands by a chair.", "c. 1666", "Newton splits white light with a prism", "", "", "Newton décompose la lumière au moyen d'un prisme de verre, wood engraving in Louis Figuier, Vies des savants illustres, 1876 edition. Wellcome Collection copy, scanned for the Internet Archive.", 0, 0, "50% 45%"),  # first screen only
 ("", "alchemist-full.jpg", "An old alchemist kneels in a dark, vaulted laboratory, gazing at a glass flask that glows with white light; two assistants work by candlelight in the shadows behind him.", "1669", "Hennig Brand discovers phosphorus", "Physics and chemistry", "#s-physics", "Joseph Wright of Derby, The Alchemist Discovering Phosphorus, 1771, reworked 1795. Derby Museum and Art Gallery.", 0, 0, "60% 70%"),
 ("", "wright-air-pump.jpg", "By the light of a single candle a lecturer in a red robe pumps the air from a glass flask holding a white cockatoo, while a family watches, one girl hiding her eyes.", "1768", "A lecturer pumps the air from a glass flask", "Research", "#research", "Joseph Wright of Derby, An Experiment on a Bird in the Air Pump, 1768. The National Gallery, London.", 0, 0, "55% 45%"),  # the Research screen
 ("", "gaspee-burning.jpg", "A British schooner burns on the water at night while men in rowing boats pull away from it.", "1772", "Rhode Islanders burn the British ship Gaspee", "", "", "Charles DeWolf Brownell, The Burning of the Gaspee, 1892. Rhode Island Historical Society, Providence.", 0, 0, "45% 45%"),  # first screen only
 ("", "adam-smith-statue.jpg", "Bronze statue of Adam Smith on a stone plinth, with St Giles' Cathedral behind him.", "1776", "Adam Smith publishes The Wealth of Nations", "Economics", "#s-economics", "Alexander Stoddart, statue of Adam Smith, bronze, 2008. Royal Mile, Edinburgh. Photograph by Stefan Schäfer, Lich, licensed CC BY-SA 4.0.", 0, 0, "66% 10%"),
 ("", "washington-crossing.jpg", "George Washington standing in a crowded rowing boat pushing through river ice, a flag behind him.", "1776", "Washington crosses the Delaware", "War, strategy and defense", "#s-warfare", "Emanuel Leutze, Washington Crossing the Delaware, 1851. The Metropolitan Museum of Art, New York.", 0, 0, "35% 45%"),
 ("", "balloon-1783.jpg", "A crowd scrambles over a wall and over each other, waving, as a striped hydrogen balloon carrying two men rises above the Tuileries in Paris.", "1783", "Charles and Robert fly the first hydrogen balloon to carry people", "", "", "Expérience du globe aérostatique de MM. Charles et Robert au jardin des Thuilleries, le 1er décembre 1783, coloured print. Bibliothèque nationale de France.", 0, 0, "60% 35%"),  # first screen only
 ("", "jenner-hillemacher.jpg", "A doctor leans in to vaccinate a small child held on its mother's lap in a farmhouse, while a young man and a girl watch.", "1796", "Jenner gives the first vaccination against smallpox", "Biology and medicine", "#s-biology", "Eugène-Ernest Hillemacher, Edward Jenner Vaccinating a Boy, 1884. Wellcome Collection, licensed CC BY 4.0.", 0, 0, "55% 50%"),
 ("", "napoleon-alps.jpg", "Napoleon in a billowing red cloak on a rearing white horse, pointing up toward a mountain pass; soldiers haul a cannon up the slope behind him.", "1800", "Napoleon crosses the Alps", "War, strategy and defense", "#s-warfare", "Jacques-Louis David, Napoleon Crossing the Alps, 1802 to 1803, one of five versions. Belvedere, Vienna.", 0, 0, "60% 30%"),
 ("", "constitution-guerriere.jpg", "Two sailing warships fight in a rough sea; the British frigate's masts are shot away and its sails hang torn.", "1812", "USS Constitution defeats HMS Guerriere", "", "", "Thomas Birch, Engagement Between the Constitution and the Guerrière, 1813. Museum of Fine Arts, Boston.", 0, 0, "58% 60%"),  # first screen only
 ("", "goya-madhouse.jpg", "Inmates of an asylum, many half-naked, crowd a vaulted stone room lit by one high barred window; one wears a feathered headdress, another a tricorn hat.", "c. 1815", "Goya paints the inmates of a madhouse", "Psychology", "#s-psychology", "Francisco Goya, The Madhouse, c. 1814 to 1816, oil on panel. Real Academia de Bellas Artes de San Fernando, Madrid.", 0, 0, "58% 62%"),
 ("", "wanderer-sea-of-fog.jpg", "A man in a dark coat stands with his back to us on a rocky summit, looking out over a sea of fog with mountains rising through it.", "c. 1817", "Friedrich's wanderer looks out over a sea of fog", "Philosophy and religion", "#s-philosophy", "Caspar David Friedrich, Wanderer above the Sea of Fog, c. 1817. Hamburger Kunsthalle, Hamburg.", 0, 0, "50% 42%"),
 ("", "ether-first-operation.jpg", "In a domed operating theatre a patient lies unconscious in a chair while surgeons in dark coats gather round and students watch from the tiered seats.", "1846", "Surgeons operate under ether for the first time in public", "", "", "Robert C. Hinckley, The First Operation Under Ether, 1882 to 1893. Boston Medical Library in the Francis A. Countway Library of Medicine, Boston.", 0, 0, "45% 55%"),  # first screen only
 ("", "faraday-lecture.jpg", "Michael Faraday stands at a demonstration table before a packed, tiered lecture theatre, with Prince Albert and two young princes in the front row.", "1855", "Faraday gives a Christmas lecture at the Royal Institution", "Physics and chemistry", "#s-physics", "After Alexander Blaikley, Professor Faraday Lecturing at the Royal Institution, 27 December 1855. Royal Institution, London.", 0, 0, "62% 55%"),
 ("", "london-sewers-1859.jpg", "Workmen and engineers in top hats stand on scaffolding among the great brick arches of new sewer tunnels being built.", "1859", "London builds Bazalgette's main drainage sewers", "", "", "The main drainage of the Metropolis: the tunnels from Wick Lane, near Old Ford, Bow, wood engraving, The Illustrated London News, 1859. Wellcome Collection, licensed CC BY 4.0.", 0, 0, "55% 40%"),  # first screen only
 ("", "verne-earth-to-moon.jpg", "Engraving of a huge cone-shaped shell hung with American flags beside a tall crane, men in top hats looking on.", "1865", "Verne imagines a cannon shot to the Moon", "The future", "#s-future", "Henri de Montaut, illustration for Jules Verne, From the Earth to the Moon (1865), in an 1874 edition. National Library of Poland.", 0, 0, "50% 45%"),
 ("", "seurat-grande-jatte.jpg", "Parisians of every kind, in top hats, bustles and work clothes, resting and strolling on a sunny riverbank, painted in dots.", "1884", "Parisians of every class share a Sunday afternoon", "Sociology", "#s-sociology", "Georges Seurat, A Sunday on La Grande Jatte, 1884 to 1886. The Art Institute of Chicago.", 0, 0, "50% 50%"),
 ("", "edelfelt-pasteur.jpg", "Louis Pasteur, grey-bearded and in a black coat, holds up a glass jar to study it at a laboratory bench crowded with flasks and bottles.", "1885", "Pasteur at work in his laboratory on a vaccine for rabies", "Research", "#research", "Albert Edelfelt, Louis Pasteur, 1885. Musée d'Orsay, Paris.", 0, 0, "46% 22%"),
 ("", "wright-first-flight.jpg", "The Wright Flyer, a biplane, lifts a few feet above the sand with Orville lying at the controls while Wilbur watches from the right.", "1903", "The Wright brothers make the first powered flight", "", "", "John T. Daniels, First flight of the Wright Flyer, Kill Devil Hills, North Carolina, 17 December 1903. Library of Congress.", 0, 0, "58% 40%"),  # first screen only
 ("", "ford-assembly-line.jpg", "Rows of workmen in caps bend over a long waist-high line, fitting parts onto round flywheels that slide along it.", "1913", "Ford's moving assembly line begins", "Economics", "#s-economics", "Workers on a Ford Motor Company assembly line, 1913. U.S. National Archives.", 0, 0, "45% 50%"),
 ("", "freud-halberstadt.jpg", "Sigmund Freud, grey-bearded, in a three-piece suit with a watch chain, holds a cigar and looks straight at the camera, one hand on his hip.", "c. 1921", "Freud, the founder of psychoanalysis", "Psychology", "#s-psychology", "Max Halberstadt, photograph of Sigmund Freud, c. 1921.", 0, 0, "50% 4%"),
 ("", "solvay-1927.jpg", "Twenty-nine scientists in dark suits pose in three rows outside a stone building, Marie Curie and Albert Einstein among those seated in the front row.", "1927", "Einstein, Curie and Bohr meet to debate quantum physics", "Research", "#research", "Benjamin Couprie, the Fifth Solvay Conference on Electrons and Photons, Brussels, October 1927. Institut International de Physique Solvay.", 0, 0, "56% 70%"),
 ("", "fleming-gabain.jpg", "Alexander Fleming in a white coat works at a laboratory bench crowded with flasks, culture dishes and test tubes plugged with coloured cotton.", "1928", "Fleming discovers penicillin", "", "", "Ethel Gabain, Sir Alexander Fleming, FRS, the Discoverer of Penicillin, 1944. Imperial War Museums, London.", 0, 0, "35% 45%"),  # first screen only
 ("", "iwo-jima.jpg", "Six servicemen strain together to raise a pole flying the American flag on a rubble-strewn hilltop.", "1945", "Marines raise the flag on Iwo Jima", "War, strategy and defense", "#s-warfare", "Joe Rosenthal, Associated Press, Raising the Flag on Iwo Jima, 23 February 1945. U.S. National Archives.", 0, 0, "45% 50%"),
 ("", "eniac.jpg", "Two women stand at ENIAC's tall panels of switches, dials and cables, one reaching up to a setting.", "1946", "ENIAC, the first general-purpose electronic computer, is unveiled", "Technology and AI", "#s-tech", "Betty Jennings (left) and Frances Bilas prepare ENIAC for its public unveiling, February 1946. U.S. Army photograph.", 0, 0, "72% 50%"),
 ("", "marshall-plan-france.jpg", "A new Caterpillar bulldozer stands on a dockside under the cranes while men look it over.", "1949", "Marshall Plan aid arrives in France to help it rebuild", "", "", "Marshall Plan aid arriving in France, 1949. Economic Cooperation Administration photograph, U.S. National Archives.", 0, 0, "50% 50%"),  # first screen only
 ("", "laika-1957.jpg", "Close-up of Laika, a small dog with upright ears, in her harness before the flight.", "1957", "Laika becomes the first animal to orbit the Earth", "", "", "Laika before her orbital flight, 1957. Museum of Cosmonautics and the Moscow Main Archive, via Mos.ru, licensed CC BY 4.0.", 0, 0, "70% 40%"),  # first screen only
 ("", "von-braun-office.jpg", "Wernher von Braun at his desk, pen in hand, with models of Mercury-Redstone, Juno and Saturn rockets beside him and a painting of a lunar lander behind.", "1960", "Von Braun becomes the first director of NASA's Marshall Space Flight Center", "", "", "NASA photograph, Marshall Space Flight Center, Huntsville, Alabama, September 1960.", 0, 0, "65% 40%"),  # first screen only
 ("", "kennedy-von-braun.jpg", "Wernher von Braun and President Kennedy look and point upward beside a model rocket, officials crowding around them.", "1963", "Von Braun shows Kennedy the Saturn rocket", "The future", "#s-future", "NASA photograph, Cape Canaveral, 16 November 1963.", 0, 0, "55% 35%"),
 ("", "earthrise-apollo8.jpg", "The half-lit Earth rises above the grey horizon of the Moon against black space.", "1968", "Apollo 8 sees the Earth rise over the Moon", "", "", "William Anders, Earthrise, from Apollo 8 in orbit around the Moon, 24 December 1968. NASA.", 0, 0, "56% 45%"),  # first screen only
 ("", "iphone-2007.jpg", "Steve Jobs on a dark stage below a huge screen reading iPhone, Apple reinvents the phone, as the audience holds up cameras.", "2007", "Steve Jobs introduces the iPhone", "", "", "Steve Jobs introduces the iPhone at Macworld, San Francisco, 9 January 2007. Photograph by Blake Patterson, licensed CC BY 2.0.", 0, 0, "55% 45%"),  # first screen only
 ("", "atlas-detector.jpg", "The ATLAS particle detector in its underground hall: a huge cylinder of metal plates, pipes and cables, ringed by scaffolding and yellow walkways.", "2012", "ATLAS helps find the Higgs boson", "Physics and chemistry", "#s-physics", "The ATLAS detector at CERN&rsquo;s Large Hadron Collider, 2019. Photograph by SimonWaldherr, licensed CC BY-SA 4.0.", 0, 0, "60% 55%"),
 ("", "shibuya-crossing.jpg", "Seen from above, crowds stream in every direction across a scramble crossing between tall buildings covered in signs and screens.", "2017", "Crowds cross at Shibuya, Tokyo", "Sociology", "#s-sociology", "Shibuya Crossing, Tokyo, December 2017. Photograph by Mark D, licensed CC BY-SA 2.0.", 0, 0, "55% 65%"),
 ("", "summit-supercomputer.jpg", "A long row of black computer cabinets with blue panels and green lights, the nearest marked Summit, Oak Ridge and IBM.", "2018", "Summit becomes the world's fastest computer", "Technology and AI", "#s-tech", "The Summit supercomputer, Oak Ridge National Laboratory, 2018. Photograph by Carlos Jones, ORNL, licensed CC BY 2.0.", 0, 0, "50% 45%"),
 ("", "sars-cov-2.jpg", "Colourized electron microscope image: countless small gold virus particles cluster on and stream from the blue surface of a cell.", "2020", "The virus behind COVID-19, under the microscope", "Biology and medicine", "#s-biology", "SARS-CoV-2 particles (gold) emerging from a cell grown in the lab; scanning electron micrograph, colourized, Rocky Mountain Laboratories. NIAID, licensed CC BY 2.0.", 0, 0, "50% 45%"),
 ("", "f22-raptor.jpg", "An F-22 Raptor fighter seen from below against a blue sky, banking, with white vapour streaming from its wingtips.", "2021", "An F-22 Raptor banks over a New Hampshire air show", "", "", "Tech. Sgt. Steven Tucker, U.S. Air National Guard, an F-22 Raptor at Thunder Over New Hampshire, Pease Air National Guard Base, 11 September 2021.", 0, 0, "60% 45%"),  # first screen only
 ("", "webb-cosmic-cliffs.jpg", "Glowing orange clouds of gas and dust rise like a mountain range under a deep blue sky full of bright, spiked stars.", "2022", "Webb's first images show stars being born", "The future", "#s-future", "The Cosmic Cliffs in the Carina Nebula, James Webb Space Telescope, July 2022. NASA, ESA, CSA and STScI.", 0, 0, "50% 50%"),
 ("", "starship-booster-catch.jpg", "At dusk the Super Heavy booster, its engines still burning, settles between the arms of the launch tower above a cloud of smoke.", "2024", "SpaceX catches a returning booster with the launch tower's arms", "", "", "The Super Heavy booster caught by the launch tower on Starship's fifth flight test, Starbase, Texas, 13 October 2024. Photograph by Steve Jurvetson, licensed CC BY 2.0.", 0, 0, "30% 6%"),  # first screen only
]
# each plate's column and height share (from the old album wall; kept so the plate tuples keep their shape)
from PIL import Image as _Img
_cols, _h, _ps = 4, [0.0] * 4, []
PLATES = [_p for _p in PLATES if (OUT_IMG / _p[1]).exists()]
for _p in PLATES:
    _w, _hh = _Img.open(OUT_IMG / _p[1]).size; _g = min(max(_hh / _w, 0.55), 1.3)
    _c = min(range(_cols), key=lambda i: _h[i]); _h[_c] += _g
    _ps.append(_p[:8] + (_c, round(_g, 3), _p[10]))
PLATES = _ps
# blurred copy of each plate (images.py), the backdrop of plates shown whole on the first screen
import images
SIZE = {}
for _p in PLATES:
    images.write_copies(OUT_IMG / _p[1], None, OUT_IMG / "blur")
    with _Img.open(OUT_IMG / _p[1]) as _im:
        SIZE[_p[1]] = _im.size
WHOLE = {f: images.show_whole(*wh) for f, wh in SIZE.items()}
for _stale in (OUT_IMG / "blur").glob("*.jpg"):  # a plate removed from PLATES, or whose file is gone, leaves no copy behind
    if _stale.name not in SIZE:
        _stale.unlink()
import shutil
shutil.rmtree(OUT_IMG / "small", ignore_errors=True)  # the album's small copies; the home page no longer has an album
def roman(n):
    out = ""
    for v, s in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: out += s; n -= v
    return out
PLATES = [(roman(i + 1),) + p[1:] for i, p in enumerate(PLATES)]
# the first screen's pictures, in the order they show (Washington first, then by date); credited, in no room.
# Washington is also the link-preview card and the one picture a visitor without JavaScript sees.
BANNER_FILES = ["washington-crossing.jpg", "newton-prism.jpg", "gaspee-burning.jpg", "balloon-1783.jpg", "constitution-guerriere.jpg",
                "ether-first-operation.jpg", "london-sewers-1859.jpg", "wright-first-flight.jpg", "fleming-gabain.jpg",
                "marshall-plan-france.jpg", "laika-1957.jpg", "von-braun-office.jpg", "earthrise-apollo8.jpg", "iphone-2007.jpg",
                "f22-raptor.jpg", "starship-booster-catch.jpg"]
BANNERS = [next(p for p in PLATES if p[1] == f) for f in BANNER_FILES if f in {q[1] for q in PLATES}]
BANNER = BANNERS[0]
NO = {p[1]: p[0] for p in PLATES}
LATTICE_NO = roman(len(PLATES) + 1)
SHORT_BY_FILE = {"rembrandt-aristotle.jpg": "Rembrandt, Aristotle with a Bust of Homer", "alexander-mosaic.jpg": "The Alexander Mosaic, Pompeii",
    "antikythera.jpg": "The Antikythera mechanism", "death-of-caesar.jpg": "Camuccini, The Death of Caesar",
    "botticelli-augustine.jpg": "Botticelli, Saint Augustine in His Study", "magna-carta.jpg": "Magna Carta, 1215", "rembrandt-anatomy-lesson.jpg": "Rembrandt, The Anatomy Lesson of Dr Tulp",
    "bosch-cure-of-folly.jpg": "Bosch workshop or follower, The Cure of Folly", "massys-moneylender.jpg": "Massys, The Moneylender and His Wife",
    "bruegel-harvesters.jpg": "Bruegel, The Harvesters", "alchemist-full.jpg": "Wright of Derby, The Alchemist",
    "adam-smith-statue.jpg": "Stoddart, Adam Smith", "washington-crossing.jpg": "Leutze, Washington Crossing the Delaware",
    "jenner-hillemacher.jpg": "Hillemacher, Jenner Vaccinating a Boy", "goya-madhouse.jpg": "Goya, The Madhouse",
    "napoleon-alps.jpg": "David, Napoleon Crossing the Alps", "wanderer-sea-of-fog.jpg": "Friedrich, Wanderer above the Sea of Fog",
    "faraday-lecture.jpg": "After Blaikley, Faraday Lecturing", "verne-earth-to-moon.jpg": "De Montaut, From the Earth to the Moon",
    "seurat-grande-jatte.jpg": "Seurat, A Sunday on La Grande Jatte", "ford-assembly-line.jpg": "Ford assembly line, 1913",
    "freud-halberstadt.jpg": "Halberstadt, Sigmund Freud", "iwo-jima.jpg": "Rosenthal, Raising the Flag on Iwo Jima",
    "eniac.jpg": "U.S. Army, ENIAC", "kennedy-von-braun.jpg": "NASA, Kennedy and von Braun", "ter-borch-munster.jpg": "ter Borch, The Ratification of the Treaty of Münster",
    "atlas-detector.jpg": "The ATLAS detector, CERN", "shibuya-crossing.jpg": "Shibuya Crossing, Tokyo", "summit-supercomputer.jpg": "Summit, Oak Ridge",
    "sars-cov-2.jpg": "NIAID, SARS-CoV-2", "webb-cosmic-cliffs.jpg": "NASA, Webb's Cosmic Cliffs",
    "gaspee-burning.jpg": "Brownell, The Burning of the Gaspee", "constitution-guerriere.jpg": "Birch, Constitution and Guerrière",
    "wright-first-flight.jpg": "Daniels, The first flight", "earthrise-apollo8.jpg": "Anders, Earthrise",
    "newton-prism.jpg": "Figuier, Newton and the prism", "london-sewers-1859.jpg": "Illustrated London News, The main drainage",
    "laika-1957.jpg": "Museum of Cosmonautics, Laika", "von-braun-office.jpg": "NASA, Von Braun at Marshall",
    "f22-raptor.jpg": "Tucker, F-22 Raptor", "ether-first-operation.jpg": "Hinckley, The First Operation Under Ether",
    "fleming-gabain.jpg": "Gabain, Sir Alexander Fleming", "marshall-plan-france.jpg": "ECA, Marshall Plan aid in France",
    "iphone-2007.jpg": "Patterson, Jobs and the iPhone", "starship-booster-catch.jpg": "Jurvetson, The booster caught",
    "wright-air-pump.jpg": "Wright of Derby, An Experiment on a Bird in the Air Pump", "balloon-1783.jpg": "Charles and Robert's balloon",
    "edelfelt-pasteur.jpg": "Edelfelt, Louis Pasteur", "solvay-1927.jpg": "Couprie, The Solvay Conference"}
SHORT = {p[0]: SHORT_BY_FILE[p[1]] for p in PLATES}
def plate_data(p):
    """The data-* attributes home.js reads for a painting's caption."""
    no, f, alt, yr, what, subj, href, credit, col, grow, pos = p
    return " ".join(f'data-{k}="{html.escape(v, quote=True)}"' for k, v in
                    (("yr", yr), ("what", what), ("subj", subj), ("href", href), ("credit", SHORT[no]), ("no", no)))
def slide(p, on=False, eager=False, fill=False):
    """One painting filling the screen: the banner, or one of a room's paintings. An eager one has its image address
    set; the others keep it in data-src until home.js loads them. On the first screen a tall or small painting
    (images.show_whole) is shown whole over its blurred copy (about 1 KB, always loaded); with fill (the rooms) every
    painting fills the screen, cropped around its focal point. A lazy painting that shows first also carries a copy
    in <noscript>, so a visitor without JavaScript sees each room's first painting."""
    no, f, alt, yr, what, subj, href, credit, col, grow, pos = p
    w, h = SIZE[f]
    whole = WHOLE[f] and not fill  # a room's paintings always fill the screen, tall ones too
    src = f'src="assets/img/{f}" fetchpriority="high"' if eager else f'data-src="assets/img/{f}"'
    bg = f'<img class="bg" src="assets/img/blur/{f}" alt="">' if whole else ""
    cls = "slide" + (" whole" if whole else "") + (" on" if on else "")
    look = f'alt="" style="--w:{w};--h:{h};--pos:{pos};object-position:{pos}"'
    fallback = f'<noscript><img class="art" src="assets/img/{f}" loading="lazy" {look}></noscript>' if on and not eager else ""
    return f'<figure class="{cls}" {plate_data(p)}>{bg}<img class="art" {src} {look}>{fallback}</figure>'
first = BANNER
BANNER_SLIDES = "".join(slide(p, on=(k == 0), eager=(k == 0)) for k, p in enumerate(BANNERS))  # the first eager, the rest lazy

# ---------------------------------------------------------------- writing: one room per subject
def essay_list(items):
    """A room's essays, under its title: each one's short title (a link to its page), its first sentence and its date."""
    return ('<ul class="room-essays">' + "".join(
        f'<li><a href="{t["folder"]}/{t["slug"]}/">{html.escape(t["meta"]["short"], quote=False)}</a>'
        f'<span class="d">{html.escape(t["meta"]["summary"], quote=False)}</span>'
        f'<span class="when">{html.escape(t["meta"]["date"], quote=False)}</span></li>' for t in items) + "</ul>")


def room(anchor, title, note=None, cls="room"):
    """A subject's room: one screen tall. Its paintings (lazy; home.js loads them as the visitor nears the room) fill
    the screen behind the title, one at a time, and change by themselves every 6 seconds while half the room is on
    screen (home.js, which also adds the pause button); the caption names the painting showing, starting with the first."""
    ps = [p for p in PLATES if p[6] == "#" + anchor and p[1] not in BANNER_FILES]
    more = (f'<a class="room-more" href="{room_address(anchor)}">All {len(ESSAYS[anchor])} in {title}'
            f'<span aria-hidden="true"> &rarr;</span></a>' if anchor in FULL_ROOMS else "")
    words = (essay_list(ESSAYS[anchor][:ROOM_SHOWN]) + more if anchor in ESSAYS  # a room with essays lists them in place of its note
             else f'<p class="room-soon">{one("room note: " + title) if note is None else note}</p>')
    if anchor == "research":  # Research lists its newest papers, then a link to its own page with all of them
        papers = [t for t in TEXTS if t["folder"] == "research"]
        label = f"All {len(PAPERS)} papers" if len(PAPERS) > 1 else "The paper"
        words = ((essay_list(papers[:ROOM_SHOWN]) if papers else "") + f'<a class="room-more" href="research/">{label}'
                 f'<span aria-hidden="true"> &rarr;</span></a><p class="room-line">{note}</p>')
    slides = "".join(slide(p, on=(k == 0), fill=True) for k, p in enumerate(ps))
    cap = (f'<div class="caption"><span class="yr">{ps[0][3]}</span> <span class="what">{ps[0][4]}</span> '
           f'<span class="credit">{SHORT[ps[0][0]]}</span></div>') if ps else ""
    return (f'<section class="{cls}" id="{anchor}" aria-labelledby="{anchor}-h"><div class="room-stick">'
            f'<div class="room-bg" aria-hidden="true"><div class="slides">{slides}</div><div class="room-shade"></div></div>'
            f'<div class="room-words"><div class="room-text"><h2 id="{anchor}-h">{title}</h2>'
            f'{words}</div>{cap}</div></div></section>')
OUT.mkdir(exist_ok=True)
ROOMS = '<div class="rooms">' + "".join(room(a, t) for a, t in SUBJECTS) + '</div>'

BIO = one("bio")
def make_card():
    """The 1200x630 link preview picture: the banner painting, darkened at the left and at the bottom, with the name."""
    from PIL import Image, ImageChops, ImageDraw, ImageFont
    w, h = 1200, 630
    with Image.open(OUT_IMG / BANNER[1]) as im:
        im = im.convert("RGB")
        im = im.crop((round(im.width * .01), round(im.height * .01), round(im.width * .99), round(im.height * .99)))  # drop the photo's dark edge
        scale = max(w / im.width, h / im.height)
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        left, top = (im.width - w) // 2, (im.height - h) // 2
        im = im.crop((left, top, left + w, top + h))
    left = Image.new("L", (w, 1))
    left.putdata([round(200 * max(0.0, 1 - x / (w * 0.55))) for x in range(w)])
    bottom = Image.new("L", (1, h))
    bottom.putdata([round(235 * min(1.0, max(0.0, (y - 0.4 * h) / (0.35 * h)))) for y in range(h)])
    shade = ImageChops.lighter(left.resize((w, h)), bottom.resize((w, h)))  # the darker of the two shades at each point
    im = Image.composite(Image.new("RGB", (w, h), (10, 9, 8)), im, shade)
    d = ImageDraw.Draw(im)
    fonts = OUT / "assets" / "fonts"
    d.text((72, h - 132), NAME, font=ImageFont.truetype(str(fonts / "libre-caslon-display-normal-400-latin.woff2"), 100),
           fill=(245, 241, 234), anchor="ls")
    d.text((76, h - 76), SITE_URL.split("//")[1].rstrip("/"), font=ImageFont.truetype(str(fonts / "IBMPlexSans-Regular-Latin1.woff2"), 30),
           fill=(220, 213, 202), anchor="ls")
    im.save(OUT / CARD, "JPEG", quality=85, optimize=True, progressive=True)


make_card()
CARD_ALT = html.escape(f"{NAME}, over a detail of {SHORT[BANNER[0]]}")
# who the site belongs to, for search engines: the name, the address, and the https links in [contact line]
_same = [a for _, a in sitetext.LINK.findall(" ".join(TEXT[sitetext.key("contact line")])) if a.startswith("https://")]


def ld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>\n"


# and, for an ORCID record among them, a rel="me" line in every page's head: the site and the record are one person
ME_LINKS = "".join(f'<link rel="me" href="{html.escape(a, quote=True)}">\n' for a in _same if a.startswith(sitetext.ORCID))
JOB_TITLE = "Researcher and software designer"  # for search engines only; never shown on the page
PERSON_LD = (ld({"@context": "https://schema.org", "@type": "Person", "name": NAME, "jobTitle": JOB_TITLE, "url": SITE_URL,
                 "sameAs": _same})
             + ld({"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE_URL}))

def paper(p, root):
    """One paper on the Research page: its title, where it stands, its summary, and its links one per line."""
    links = "<br>".join(sitetext.inline(line, root) for line in p["links"])
    return (f'<article class="paper">\n<h2>{sitetext.inline(p["title"], root)}</h2>\n'
            f'<p class="small">{sitetext.inline(p["status"], root)}</p>\n<p>{sitetext.inline(p["summary"], root)}</p>\n'
            + (f'<p class="small">{links}</p>\n' if links else "") + "</article>\n")


# Research on the home page is its room alone: its newest papers and a link to the Research page, which lists them all
RESEARCH = "" if not PAPERS else f"""<div class="rooms">{room("research", "Research", note=one("research line"), cls="room research-room")}</div>
"""

FEATURED_BLOCK = "" if not FEATURED else f"""<div class="split" style="margin-top:clamp(32px,4vw,56px)">
<div class="stack">
<h3>{one("featured heading")}</h3>
</div>
<ul class="links featured">
{chr(10).join(link_item(t, d, "d") for t, d in FEATURED)}
</ul>
</div>
"""

home = page("Jak Potvin", "", "home", f"""
<section class="intro" id="intro" aria-label="Introduction">
<div class="intro-stage">
<div class="hero">
<div class="slides" aria-hidden="true">
{BANNER_SLIDES}
</div>
<div class="shade" aria-hidden="true"></div>
<div class="intro-text">
<h1>{one("name")}</h1>
<p class="lede">{one("tagline")}</p>
<p class="note">{BIO}</p>
<nav class="intro-links" aria-label="Jump to">{" ".join(sitetext.inline(x) for x in TEXT["first screen links"] if PAPERS or "(#research)" not in x)}</nav>
</div>
<div class="caption">
<span class="yr">{first[3]}</span>
<span class="what">{first[4]}</span>
<span class="credit">{SHORT[first[0]]}</span>
</div>
<p class="cue">{one("scroll cue")}</p>
</div>
</div>
</section>

<section id="writing" aria-labelledby="writing-h">
<div class="split">
<h2 id="writing-h">Writing</h2>
<div class="stack">
<p class="lede">{one("writing intro")}</p>
<p class="small">{one("writing note")}</p>
</div>
</div>
</section>
{ROOMS}
{RESEARCH}
<section id="projects" aria-labelledby="projects-h">
<div class="split">
<div class="stack">
<h2 id="projects-h">Projects</h2>
<h3 style="margin-top:18px">{one("atoms heading")}</h3>
<p class="small">{one("atoms plate note")}</p>
</div>
<div class="stack">
<p class="lede">{one("atoms lede")}</p>
<p>{one("atoms text")}</p>
<ul class="links narrow">
{chr(10).join(link_item(t, d, "soon") for t, d in ATOMS_LINKS)}
</ul>
</div>
</div>
{FEATURED_BLOCK}<div class="split" style="margin-top:clamp(32px,4vw,56px)">
<div class="stack">
<p class="count"><span class="n" data-to="{COUNT.group(1)}">{COUNT.group(1)}</span><span class="plus">{COUNT.group(2)}</span> <span class="lab">{sitetext.inline(COUNT.group(3))}</span></p>
<h3>{one("other software heading")}</h3>
<p class="small">{one("other software text")}</p>
<p class="small">{one("other software link")}</p>
</div>
<ul class="links areas">
{chr(10).join(link_item(t, d, "d") for t, d in AREAS)}
</ul>
</div>
</section>

<section id="contact" aria-labelledby="contact-h" style="border-bottom:1px solid var(--ink)">
<div class="split">
<h2 id="contact-h">Contact</h2>
<div class="stack">
<p>{one("contact text")}</p>
<p class="small">{one("contact line")}</p>
</div>
</div>
</section>
""", home=True, url=SITE_URL, head=PERSON_LD)

# ---------------------------------------------------------------- atoms page
data = json.load(open(COUNTS))
by_id = {e["id"]: e for e in data["entries"] if e["tip_kind"] == "mechanosynthesis_tool"}
GROUPS = [
    ("Adding carbon to a prepared site", [("cbn-fig5i-ir-c2", "First carbon pair"), ("cbn-fig5j-2ir-c2", "Second pair beside it"),
                                          ("cbn-fig5k-ir-c2-c4", "Extending one pair to four atoms"), ("cbn-fig5l-2ir-c4", "Extending the second pair")]),
    ("Adding carbon to bare silicon", [("blue-c2-donation-eaoge", "Earlier tool, no prepared site")]),
    ("Removing hydrogen", [("barrera-h-abstraction-first-db", "First hydrogen, from anywhere"),
                           ("barrera-h-abstraction-first-db-on-target", "First hydrogen, from the targeted atom"),
                           ("barrera-h-abstraction-second-db", "Second hydrogen, from anywhere"),
                           ("barrera-ir-db-pair-configuration", "Second hydrogen, in the right place")]),
    ("Removing silicon", [("blue-si-abstraction-maoc-4k", "Redesigned tool at 4 K"), ("blue-si-abstraction-maoc-77k", "Redesigned tool at 77 K")]),
]
used = {i for _, rows in GROUPS for i, _ in rows}
assert used == set(by_id), set(by_id) ^ used  # every mechanosynthesis entry is shown once
pos = lambda v: max(0.0, (v * 100 - 40) / 60 * 100)
fmt = lambda v: f"{v * 100:.1f}".rstrip("0").rstrip(".") + "%"
rows = []
for title, items in GROUPS:
    rows.append(f"<h4>{title}</h4>")
    for i, label in items:
        e = by_id[i]; p = e["k"] / e["n"]; lo, hi = e["wilson_low"], e["wilson_high"]
        rows.append(
            f'<div class="row"><span>{label}</span><span class="n"><b>{e["k"]} of {e["n"]}</b> &middot; {fmt(p)}</span>'
            f'<span class="track" role="img" aria-label="{fmt(p)}, 95% range {fmt(lo)} to {fmt(hi)}">'
            f'<span class="band" style="left:{pos(lo):.1f}%;width:{pos(hi) - pos(lo):.1f}%"></span>'
            f'<span class="dot" style="left:{pos(p):.1f}%"></span></span></div>')
chart = ('<div class="chart"><div class="axis"><span></span><span></span><span class="scale">'
         '<span style="left:0">40%</span><span style="left:33.3%">60%</span><span style="left:66.7%">80%</span>'
         '<span style="left:100%">100%</span></span></div>' + "".join(rows) + "</div>")

atoms_page = page("Atom by atom | Jak Potvin", "../", "projects", f"""
<section aria-labelledby="atoms-h">
<div class="split">
<div class="stack">
<h1 id="atoms-h">Atom by atom</h1>
<p class="lede">AI is making design nearly free. Making things is becoming the bottleneck. Atomically precise manufacturing is how the physical world catches up, and it starts with knowing how reliable each atomic step is.</p>
<p>I build the open data and tools that measure that. This page sets out what has been measured so far, using only published counts.</p>
</div>
<figure class="plate"><div class="frame">{lattice}</div><figcaption><span>{LATTICE_CAPTION}</span></figcaption></figure>
</div>
<div class="figures">
<div><span class="v">84 to 97%</span><span class="k">Success of each step in a published four-step carbon build at 4 K.</span><span class="tag">Measured</span></div>
<div><span class="v">About 10</span><span class="k">Longest counted run of steps in a row: silicon atoms removed one by one at 77 K.</span><span class="tag">Measured</span></div>
<div><span class="v">5%</span><span class="k">Share of 100-site arrays that come out perfect at 97% per site, the best measured dopant placement.</span><span class="tag">Calculated</span></div>
<div><span class="v">1 in 100,000</span><span class="k">Most failed steps a check could miss, for a million-step part to come out perfect half the time.</span><span class="tag">Model</span></div>
</div>
</section>

<section aria-labelledby="counts-h">
<h2 id="counts-h">Every published step with a count</h2>
<p style="margin-top:12px">Dot: the measured rate. Bar: its 95% range, which is wide when the count is small. Each count comes with the sentence it was read from, checked by script against the paper.</p>
{chart}
<p class="small" style="margin-top:16px">Sources: three preprints from CBN Nano Technologies, <a href="https://arxiv.org/abs/2605.27250">arXiv:2605.27250</a>, <a href="https://arxiv.org/abs/2606.13876">arXiv:2606.13876</a> and <a href="https://arxiv.org/abs/2512.24431">arXiv:2512.24431</a>. None is peer reviewed yet, and none has been repeated by a second lab.</p>
</section>

<section aria-labelledby="edit-h">
<div class="split">
<h2 id="edit-h">Editing comes before building</h2>
<div class="stack">
<p>Building a whole object atom by atom is decades away. Editing a few atoms in a valuable device is not. Quantum processors are already made by placing single phosphorus atoms in silicon, and a useful device needs only about ten of them in the right places.</p>
<p>The hard part is scale. At 97% per site, a ten-atom device comes out right about three times in four, but a hundred-site array comes out perfect only one time in twenty. That makes checking every site, and reworking the failures, the real job. It is the part I work on.</p>
</div>
</div>
</section>

<section aria-labelledby="build-h">
<h2 id="build-h">What I build</h2>
<ul class="links" style="margin-top:22px">
<li><a class="t" href="https://github.com/JakPot42/mechdb">mechdb</a><span class="d">An open dataset of atom-by-atom fabrication outcomes, each tied to its source. Data preview, version 0.0.1.</span></li>
<li><a class="t" href="../research/verification-budget/">A verification budget</a><span class="d">A paper on how reliable each step, check and repair must be for a long build. Working paper, December 2026.</span></li>
<li><a class="t" href="calculator/index.html">Atom Factory Calculator</a><span class="d">Good parts per day from measured rates, with every input labelled measured, estimated or made up.</span></li>
<li><span class="t">The bottleneck map</span><span class="d">Each obstacle to this kind of manufacturing, with today&rsquo;s best number and the number needed. Coming soon.</span></li>
<li><span class="t">sidb-check</span><span class="d">A checker for published logic gates built from single silicon atoms. In preparation.</span></li>
</ul>
</section>

<section aria-labelledby="moves-h">
<h2 id="moves-h">What would move the question</h2>
<p style="margin-top:12px">Whether this becomes manufacturing is unproven. In the papers I have read, none of these has been reported yet. Each would change the picture.</p>
<ol class="moves">
<li>A build of a hundred steps or more, with the outcome of every step counted.</li>
<li>A failed step detected and repaired, with how often the check misses and how often the repair works.</li>
<li>A spent tool reloaded and used again, with counts.</li>
<li>Carbon placed well above 4 K. Silicon removal has been shown at 77 K.</li>
<li>The same step repeated by a second, independent lab.</li>
<li>Raw outcome data released, so others can check the counts.</li>
</ol>
</section>
""", url=SITE_URL + "atoms/")


# ---------------------------------------------------------------- list of plates (full credits)
FULL = {p[0]: p[7] for p in PLATES}
FULL[NO["kennedy-von-braun.jpg"]] = "Wernher von Braun explains the Saturn rocket to President John F. Kennedy, Cape Canaveral, 16 November 1963. NASA photograph."
FULL[LATTICE_NO] = "The top layer of a silicon crystal, drawn for this site."
US_GOV = "Work of the U.S. government; public domain."
PUBLISHED_1927 = "Public domain in the United States: published in 1927."
NASA = "NASA images are generally not subject to copyright in the United States."
NOTE_BY_FILE = {"solvay-1927.jpg": PUBLISHED_1927, "eniac.jpg": US_GOV, "kennedy-von-braun.jpg": NASA, "webb-cosmic-cliffs.jpg": NASA,
    "earthrise-apollo8.jpg": NASA, "von-braun-office.jpg": NASA, "f22-raptor.jpg": US_GOV, "marshall-plan-france.jpg": US_GOV,
    "iwo-jima.jpg": "Public domain in the United States: its copyright was not renewed.",
    **{f: "Wikimedia Commons." for f in ("adam-smith-statue.jpg", "magna-carta.jpg", "death-of-caesar.jpg", "alexander-mosaic.jpg", "antikythera.jpg",
                                         "atlas-detector.jpg", "shibuya-crossing.jpg", "summit-supercomputer.jpg", "sars-cov-2.jpg")}}
NOTES = {NO[f]: t for f, t in NOTE_BY_FILE.items() if f in NO}
YEAR = {p[0]: p[3] for p in PLATES}
YEAR[LATTICE_NO] = "Atoms page"
CC_LICENCE = re.compile(r"CC (BY(?:-SA)?) (\d\.\d)")
def link_licence(credit):
    """'CC BY-SA 2.0' in a credit becomes a link to that licence's page at creativecommons.org."""
    return CC_LICENCE.sub(lambda m: f'<a href="https://creativecommons.org/licenses/{m.group(1).lower()}/{m.group(2)}/">{m.group(0)}</a>', credit)
items = "\n".join(f'<li><span class="pl">{YEAR[n]}</span><span>{link_licence(FULL[n])}{(" " + NOTES[n]) if n in NOTES else ""}</span></li>' for n in [p[0] for p in PLATES] + [LATTICE_NO])
plates_page = page("Picture credits | Jak Potvin", "", "", f"""
<section aria-labelledby="pl-h">
<h1 id="pl-h" style="font-size:clamp(36px,5vw,56px)">Picture credits</h1>
<p class="small" style="margin-top:12px">Paintings, drawings and sculpture reproduced here are in the public domain; photographs are credited to their makers. Where a picture is used under a Creative Commons licence, the licence is linked. The copies here are resized, and some are cropped.</p>
<ol class="plates-list">
{items}
</ol>
</section>
""", url=SITE_URL + "plates.html")
OUT.mkdir(exist_ok=True)
(OUT / "index.html").write_text(home, encoding="utf-8", newline="\n")
(OUT / "plates.html").write_text(plates_page, encoding="utf-8", newline="\n")
(OUT / "atoms").mkdir(exist_ok=True)
(OUT / "atoms" / "index.html").write_text(atoms_page, encoding="utf-8", newline="\n")
calc = open(CALC, encoding="utf-8").read()
back = ('<div style="max-width:1180px;margin:0 auto;padding:14px 20px 0;display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 22px;'
        'font:14px/1.5 \'IBM Plex Sans\',system-ui,sans-serif"><a href="../index.html">Atom by atom</a>'
        '<nav aria-label="Site" style="display:flex;flex-wrap:wrap;gap:4px 22px">'
        + "".join(f'<a href="../../index.html#{k}">{t}</a>' for t, k in MENU) + '</nav></div>')
assert calc.count("<body>") == 1
(OUT / "atoms" / "calculator").mkdir(exist_ok=True)
assert calc.count("</head>") == 1 and "<title>" in calc
calc_title = html.unescape(re.search(r"<title>(.*?)</title>", calc).group(1))
calc_head = (f'<meta name="description" content="{html.escape(" ".join(TEXT["page description"]))}">\n'
             + social(calc_title, SITE_URL + "atoms/calculator/").replace("{CARD_ALT}", CARD_ALT) + ME_LINKS)
assert calc.count('href="../../assets/fonts/fonts.css"') == 1
calc = calc.replace('href="../../assets/fonts/fonts.css"', 'href="../../assets/fonts/fonts.css' + asset_v("assets/fonts/fonts.css") + '"', 1)
calc = calc.replace("</head>", calc_head + "</head>", 1).replace("<body>", "<body>\n" + back, 1)
(OUT / "atoms" / "calculator" / "index.html").write_text(calc, encoding="utf-8", newline="\n")
# a broken link anywhere on the site lands here; GitHub Pages serves 404.html at any depth, so every address starts with /
not_found = page("Page not found | Jak Potvin", "/", "", f"""
<section aria-labelledby="nf-h">
<h1 id="nf-h" style="font-size:clamp(36px,5vw,56px)">Page not found</h1>
<p style="margin-top:12px">{one("page not found", "/")}</p>
<p><a href="/index.html">Go to the home page</a></p>
</section>
""", noindex=True)
(OUT / "404.html").write_text(not_found, encoding="utf-8", newline="\n")

# ---------------------------------------------------------------- the essay and paper pages, each with its PDF
for _f in ("essays", "research", "rooms"):  # made afresh each time: no page of a text taken out, no renamed PDF, no stray file
    if (OUT / _f).is_dir():
        shutil.rmtree(OUT / _f)
for _t in TEXTS:
    _m, _slug, _folder = _t["meta"], _t["slug"], _t["folder"]
    _url = f"{SITE_URL}{_folder}/{_slug}/"
    _back = (f"../../{room_address(_m['place'])}" if _m["place"] in FULL_ROOMS  # a full room's page lists all its texts
             else f"../../index.html#{_m['place']}")
    _place = ('<a href="../../index.html#research">Research</a>' if _folder == "research"
              else f'<a href="{_back}">{html.escape(dict(SUBJECTS)[_m["place"]], quote=False)}</a>')
    _kb = round((TEXTS_DIR / _m["pdf"]).stat().st_size / 1024)
    _doi = doi_url(_m)
    _doi_line = (f'<p class="text-doi small">DOI: <a href="{html.escape(_doi, quote=True)}">{html.escape(_doi, quote=False)}</a></p>\n'
                 if _doi else "")  # the PDF prints it under the ORCID line, so the word check counts it
    # data-added marks what the site adds around Jak's words (tools/check_text.py leaves it out of the word check)
    _article = f"""<article class="text">
<p class="text-place small" data-added>{_place}</p>
<h1>{texts.inline(_m["title"], "../../")}</h1>
<p class="text-by">{html.escape(NAME, quote=False)}</p>
<p class="text-orcid small">{sitetext.inline(f"ORCID: [{_m['orcid']}]({_m['orcid']})", "../../")}</p>
{_doi_line}<p class="text-kind small">{html.escape(_m["kind"], quote=False)}</p>
<p class="text-pdf small" data-added><a href="{html.escape(_m["pdf"], quote=True)}">Download the PDF</a> ({_kb} KB)</p>
<div class="text-body">
{_t["body"]}
</div>
</article>
"""
    _ld = ld({"@context": "https://schema.org", "@type": "ScholarlyArticle" if _folder == "research" else "Article",
              "headline": _m["title"], "author": {"@type": "Person", "name": NAME, "url": SITE_URL, "sameAs": [_m["orcid"]]},
              "datePublished": _m["published"], "url": _url, "inLanguage": "en"} | ({"sameAs": [_doi]} if _doi else {}))
    # Google Scholar's tags (scholar.google.com/intl/en/scholar/inclusion.html): the PDF is the site's own copy
    _scholar = [("citation_title", _m["title"]), ("citation_author", NAME),
                ("citation_publication_date", _m["published"].replace("-", "/")),
                ("citation_pdf_url", f"{_url}{_m['pdf']}")] + ([("citation_doi", _m["doi"])] if _doi else [])
    _ld = "".join(f'<meta name="{k}" content="{html.escape(v, quote=True)}">\n' for k, v in _scholar) + _ld
    _html = page(f"{_m['short']} | {NAME}", "../../", "research" if _folder == "research" else "writing", _article,
                 url=_url, head=_ld, description=_m["summary"], og_type="article")
    (OUT / _folder / _slug).mkdir(parents=True, exist_ok=True)
    (OUT / _folder / _slug / "index.html").write_text(_html, encoding="utf-8", newline="\n")
    shutil.copyfile(TEXTS_DIR / _m["pdf"], OUT / _folder / _slug / _m["pdf"])
    for _fig in re.findall(r'<img src="([^"]+)"', _t["body"]):
        shutil.copyfile(TEXTS_DIR / _fig, OUT / _folder / _slug / _fig)
# ---------------------------------------------------------------- a full room's page: every text it lists, newest first
for _a in sorted(FULL_ROOMS):
    _title, _url = dict(SUBJECTS)[_a], SITE_URL + room_address(_a)
    _items = "".join(f'<article class="paper">\n<h2><a href="../../{t["folder"]}/{t["slug"]}/">'
                     f'{texts.inline(t["meta"]["title"], "../../")}</a></h2>\n'
                     f'<p class="small">{html.escape(t["meta"]["date"], quote=False)}</p>\n'
                     f'<p>{html.escape(t["meta"]["summary"], quote=False)}</p>\n</article>\n' for t in ESSAYS[_a])
    _body = f"""<article class="text room-page">
<p class="text-place small"><a href="../../index.html#{_a}">Writing</a></p>
<h1>{_title}</h1>
<div class="stack papers room-texts">
{_items}</div>
</article>
"""
    _ld = ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": _title, "url": _url, "inLanguage": "en",
              "hasPart": [{"@type": "ScholarlyArticle" if t["folder"] == "research" else "Article",
                           "headline": t["meta"]["title"], "url": f"{SITE_URL}{t['folder']}/{t['slug']}/"} for t in ESSAYS[_a]]})
    (OUT / room_address(_a)).mkdir(parents=True, exist_ok=True)
    (OUT / room_address(_a) / "index.html").write_text(
        page(f"{_title} | {NAME}", "../../", "writing", _body, url=_url, head=_ld,
             description=f"{_title}: essays and papers by {NAME}."), encoding="utf-8", newline="\n")
# ---------------------------------------------------------------- the Research page: every paper, newest first
if PAPERS:
    _url = SITE_URL + "research/"
    _body = f"""<article class="text room-page research-page">
<p class="text-place small"><a href="../index.html#research">Home</a></p>
<h1>Research</h1>
<p class="small research-line">{one("research line", "../")}</p>
<div class="stack papers room-texts">
{"".join(paper(p, "../") for p in PAPERS)}</div>
</article>
"""
    _ld = ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": "Research", "url": _url, "inLanguage": "en",
              "hasPart": [{"@type": "ScholarlyArticle", "headline": t["meta"]["title"], "url": f"{SITE_URL}research/{t['slug']}/"}
                          for t in TEXTS if t["folder"] == "research"]})
    (OUT / "research").mkdir(parents=True, exist_ok=True)
    (OUT / "research" / "index.html").write_text(
        page(f"Research | {NAME}", "../", "research", _body, url=_url, head=_ld, description=f"Research: papers by {NAME}."),
        encoding="utf-8", newline="\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8", newline="\n")
ADDRESSES = ([SITE_URL, SITE_URL + "atoms/", SITE_URL + "atoms/calculator/", SITE_URL + "plates.html"]
             + [f"{SITE_URL}{t['folder']}/{t['slug']}/" for t in TEXTS] + [SITE_URL + room_address(a) for a in sorted(FULL_ROOMS)]
             + ([SITE_URL + "research/"] if PAPERS else []))
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                 + "".join(f"<url><loc>{a}</loc></url>\n" for a in ADDRESSES) + "</urlset>\n", encoding="utf-8", newline="\n")
(OUT / "CNAME").write_text("jakpotvin.com\n", newline="\n")
(OUT / ".nojekyll").write_text("")
print("built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*") if p.is_file()))
