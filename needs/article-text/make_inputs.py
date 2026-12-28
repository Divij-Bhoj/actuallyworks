"""Writes eight cluttered web pages. Every sentence is marked as article or clutter, so the right answer is known.
The pages differ in how they are built: tidy HTML5, nested divs, line breaks instead of paragraphs, tables for layout, and so on."""
import html, json, pathlib
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)
e = html.escape
A = {
"news": ["The council voted on Tuesday to reopen the riverside path before the end of the month.", "Engineers had closed it in October after a section of the bank slipped into the water.", "Repairs cost slightly less than the contractor first estimated.",
  "“We tested every metre of the new wall,” said Ines Okafor, who led the works.", "Cyclists will share the path with walkers, as they did before the closure.", "A second phase will add lighting near the old boathouse.", "Residents can comment on the lighting plan until the first week of February.",
  "The boathouse itself is not part of the project.", "Its owner has asked for a separate survey of the roof.", "Councillors expect to discuss that request in the spring."],
"blog": ["I spent the winter rebuilding a wooden canoe that had sat behind a shed for eleven years.", "The hull was sound, but every seam had opened as the cedar dried out.", "My first attempt at sealing it used far too much epoxy.", "Sanding that mistake away took longer than the whole second attempt.",
  "What finally worked was warming the wood gently before applying a thin coat.", "The difference was obvious within an hour.", "I also replaced both seats with woven cane.", "Cane is slow to weave but surprisingly forgiving of errors.", "She floated level on the first try, which I still find hard to believe."],
"docs": ["The scheduler starts one worker for each queue listed in the settings file.", "A worker that stops responding is restarted after thirty seconds.", "You can change that delay with the restart_after option.", "Setting it to zero turns automatic restarts off.",
  "Jobs that were running when a worker stopped are placed back at the front of the queue.", "They keep their original identifier, so logs from both attempts can be matched.", "A job is abandoned after five attempts.", "Abandoned jobs stay visible in the dashboard for two weeks."],
"recipe": ["This soup began as a way to use up a glut of leeks from the garden.", "Slice the leeks thinly and wash them twice, because grit hides between the layers.", "Cook them slowly in butter until they collapse but have not browned.", "Add the potatoes, cover with stock, and simmer for twenty minutes.",
  "Blend only half of the soup if you like some texture.", "A spoonful of mustard at the end sharpens the whole pot.", "It keeps for three days in the fridge and freezes well.", "Reheat it gently, since boiling makes the potato gluey."],
"brbr": ["The museum's oldest clock has not kept time since 1911.", "Its maker left no drawings, and two earlier repairs removed parts that nobody recorded.", "Curators decided this year to scan the movement instead of dismantling it.", "The scan showed a cracked wheel hidden behind the striking train.",
  "A replacement was cut from brass of a similar age.", "Visitors heard the clock strike for the first time in more than a century last Sunday.", "It loses about two minutes a day, which the staff consider a triumph."],
"interview": ["Marta Lindqvist has mapped caves on four continents, usually lying on her stomach.", "She says the hardest part is not the tight spaces but the arithmetic afterwards.", "Every measurement carries a small error, and the errors add up along a passage.", "Closing a loop is the only way to learn how wrong you have been.",
  "Her longest survey took nine years and produced a single sheet of paper.", "She keeps a copy of it above her desk.", "Younger surveyors use lasers, and she envies them only slightly.", "Batteries fail in the cold, she points out, while pencils do not."],
"short": ["The swimming pool will close at noon on Friday for maintenance.", "It reopens on Saturday at the usual time.", "Season tickets will be extended by one day."],
"spanish": ["La biblioteca municipal abrirá también los domingos a partir de marzo.", "El cambio responde a una petición firmada por más de dos mil vecinos.", "Durante el primer mes habrá talleres gratuitos de encuadernación.", "El horario de verano no se modificará por ahora.",
  "Las salas de estudio podrán reservarse por teléfono o en el mostrador.", "El ayuntamiento calcula que el gasto adicional será pequeño.", "La directora espera que las familias aprovechen las mañanas."],
}
MORE = {'news': ['The path carries about nine hundred people on a summer weekend.', 'Many of them had been using the towpath on the opposite bank, which floods in heavy rain.', 'A temporary footbridge was considered and rejected as too expensive.', 'The new wall sits on steel piles driven eleven metres into the clay.', 'Sensors buried behind it will report any movement to the county’s engineers.', 'Local businesses said trade fell by a fifth while the path was closed.', 'The café beside the weir plans to extend its opening hours in response.'],
 'blog': ['Before starting I photographed every joint, which turned out to be the best hour of the whole project.', 'Half of the brass screws snapped as soon as I touched them.', 'I drilled out the broken ones and filled the holes with cedar plugs.', 'A neighbour lent me a set of clamps that he had not used since the eighties.', 'We drank a lot of tea while waiting for things to dry.', 'The varnish needed five coats, with a light sanding between each.', 'Next winter I want to build a paddle to match.'],
 'docs': ['Each worker writes a short heartbeat to the log so that slow jobs can be told apart from stuck ones.', 'The heartbeat costs very little and should be left on in production.', 'Queues are read in the order in which they appear in the file.', 'If two queues share a name, the second one is ignored and a warning is printed.'],
 'interview': ['The work began by accident, when a friend dropped a compass down a shaft and asked her to help find it.', 'They found the compass, and behind it a passage that appeared on no map.', 'Since then she has drawn more than sixty kilometres of tunnel by hand.', 'She sleeps badly the night before a trip and very well the night after.', 'Asked whether she has ever been lost, she laughs and says only above ground.'],
 'spanish': ['La medida se probó el año pasado en dos barrios con buenos resultados.', 'Entonces la asistencia creció casi un tercio respecto a los meses anteriores.', 'El personal trabajará en turnos rotativos acordados con los sindicatos.', 'También se renovarán los ordenadores de la planta baja antes del verano.']}
for k, v in MORE.items(): A[k] = A[k][:4] + v + A[k][4:]
C = {
"nav": ["Subscribe for unlimited access", "Sign in to your account", "Browse all newsletters"],
"cookie": ["We use cookies to improve your experience on this site.", "You can change your choices at any time in the privacy centre."],
"ad": ["Advertisement: save forty percent on garden furniture this weekend only.", "Sponsored: the mattress that doctors talk about."],
"related": ["Read more: ten walks you can finish before lunch", "Related: why the ferry timetable changed again", "Most popular: the bakery that sells out by eight"],
"comments": ["Great post, I had the same problem with my kayak last year!", "First time commenting here, love the photos.", "Does anybody know where to buy the thin epoxy?"],
"footer": ["All rights reserved by the Example Media Group.", "Contact our advertising department for current rates.", "Terms of use and accessibility statement"],
"share": ["Share this story on your favourite network", "Copy the link to your clipboard"],
"signup": ["Get our best stories in your inbox every morning.", "Enter your email address to join ninety thousand readers."],
}
p = lambda xs, t="p": "\n".join(f"<{t}>{e(x)}</{t}>" for x in xs)
para = lambda xs, n=3: "\n".join(f"<p>{e(' '.join(xs[i:i + n]))}</p>" for i in range(0, len(xs), n))   # paragraphs of a few sentences, as people write them
li = lambda k: "<ul>" + "".join(f'<li><a href="/{k}/{i}">{e(x)}</a></li>' for i, x in enumerate(C[k])) + "</ul>"
doc = lambda title, body, lang="en", head="": f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><title>{e(title)}</title>{head}</head>\n<body>{body}</body></html>\n'
used = {}
def make(name, title, body, clutter, lang="en", head=""):
    used[name] = [x for k in clutter for x in C[k]]
    (out / f"{name}.html").write_text(doc(title, body, lang, head), encoding="utf-8")

a = A["news"]
make("news", "Riverside path to reopen", f'<header><nav>{li("nav")}</nav></header><div id="cookie-banner" role="dialog">{p(C["cookie"])}<button>Accept</button></div><main><article><h1>Riverside path to reopen</h1><p class="byline">By Sam Hale</p>'
     f'{para(a[:6])}<aside class="related">{li("related")}</aside>{para(a[6:12])}<div class="ad-slot">{p(C["ad"])}</div>{para(a[12:])}<div class="share-tools">{p(C["share"])}</div></article></main><footer>{p(C["footer"])}</footer>', ["nav", "cookie", "related", "ad", "share", "footer"])
a = A["blog"]
make("blog", "Rebuilding a canoe", f'<div class="site"><div class="menu">{li("nav")}</div><div class="content-wrap"><div class="post hentry"><h2 class="entry-title">Rebuilding a canoe</h2><div class="entry-content">{para(a[:4], 4)}<figure><img src="canoe.jpg" alt=""></figure>{para(a[4:])}</div></div>'
     f'<div id="comments"><h3>3 comments</h3>' + "".join(f'<div class="comment"><span>guest{i}</span><p>{e(x)}</p></div>' for i, x in enumerate(C["comments"])) + f'</div></div><div class="sidebar widget-area">{li("related")}<div class="widget">{p(C["signup"])}</div></div><div class="colophon">{p(C["footer"])}</div></div>', ["nav", "comments", "related", "signup", "footer"])
a = A["docs"]
make("docs", "Scheduler - Handbook", f'<div class="layout"><div class="toc">{li("nav")}</div><div class="page"><h1>Scheduler</h1><p>{e(a[0])} {e(a[1])}</p><ul><li>{e(a[2])}</li><li>{e(a[3])}</li></ul><h2>Restarts</h2><blockquote><p>{e(a[4])}</p></blockquote>{para(a[5:-2])}'
     f'<table><tr><td>{e(a[-2])}</td></tr><tr><td>{e(a[-1])}</td></tr></table></div><div class="feedback">{p(C["share"])}</div></div><div class="foot">{p(C["footer"])}</div>', ["nav", "share", "footer"])
a = A["recipe"]
make("recipe", "Leek and potato soup", f'<nav>{li("nav")}</nav><div class="wprm"><h1>Leek and potato soup</h1><section><p>{e(a[0])}</p></section><div class="promo">{p(C["ad"])}</div><section class="method"><h2>Method</h2><ol>' + "".join(f"<li>{e(x)}</li>" for x in a[1:6]) +
     f'</ol></section><div class="newsletter">{p(C["signup"])}</div><section class="storage"><h2>Storage</h2>{p(a[6:])}</section></div><section class="more">{li("related")}</section><footer>{p(C["footer"])}</footer>', ["nav", "ad", "signup", "related", "footer"])
a = A["brbr"]
make("brbr", "The clock that woke up", f'<table width="100%"><tr><td colspan="2">{li("nav")}</td></tr><tr><td width="70%"><font size="5"><b>The clock that woke up</b></font><br><br>' + "<br><br>".join(e(" ".join(a[i:i + 2])) for i in range(0, len(a), 2)) + f'</td><td width="30%">{li("related")}<br>{"<br>".join(e(x) for x in C["ad"])}</td></tr><tr><td colspan="2">{"<br>".join(e(x) for x in C["footer"])}</td></tr></table>', ["nav", "related", "ad", "footer"])
a = A["interview"]
divs = lambda xs: "".join(f'<div class="css-1x{i}"><div class="css-9p"><span>{e(x)}</span></div></div>' for i, x in enumerate(" ".join(xs[j:j + 3]) for j in range(0, len(xs), 3)))
make("interview", "The cave surveyor", f'<div id="root"><div class="css-a1">{li("nav")}</div><div class="css-b2"><h1>The cave surveyor</h1>{divs(a[:6])}<div class="css-z8"><div>{p(C["signup"])}</div></div>{divs(a[6:])}</div><div class="css-c3">{li("related")}</div><div class="css-d4">{p(C["cookie"])}{p(C["footer"])}</div></div>', ["nav", "signup", "related", "cookie", "footer"])
a = A["short"]
make("short", "Pool closed on Friday", f'<header>{li("nav")}</header><main><h1>Pool closed on Friday</h1>{p(a)}</main><aside>{li("related")}{p(C["signup"])}</aside><footer>{p(C["cookie"])}{p(C["footer"])}</footer>', ["nav", "related", "signup", "cookie", "footer"])
a = A["spanish"]
make("spanish", "La biblioteca abrirá los domingos", f'<header>{li("nav")}</header><article><h1>La biblioteca abrirá los domingos</h1>{para(a[:6])}<div class="publicidad">{p(C["ad"])}</div>{para(a[6:])}</article><section class="relacionados">{li("related")}</section><footer>{p(C["footer"])}</footer>', ["nav", "ad", "related", "footer"], "es")
(out / "truth.json").write_text(json.dumps({"article": A, "clutter": used}, ensure_ascii=False, indent=1), encoding="utf-8")
