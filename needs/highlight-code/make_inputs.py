"""Writes one short program in each of ten languages. In the text below, ⟦kind:words⟧ marks what the words are:
c comment, s text in quotes, k keyword, n number, r a regular expression,
p a plain name that only looks like one of those.
The marks are taken out of the files and kept in truth.txt as positions."""
import json, pathlib, re
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)

CODE = {
    "python": '''⟦c:# Adds up "today's" orders⟧
⟦k:from⟧ decimal ⟦k:import⟧ Decimal

⟦k:class⟧ Order:
    ⟦s:"""One order. # not a comment, def is not a keyword here"""⟧

    ⟦k:def⟧ ⟦p:total⟧(self, items, rate=⟦n:0.2⟧):
        link = ⟦s:"https://example.com/#orders"⟧
        quote = ⟦s:'it\\'s "fine"'⟧
        raw = r⟦s:"C:\\new\\table"⟧
        ⟦p:class_name⟧ = f⟦s:"Order "⟧f⟦s:"for "⟧
        label = f"⟦s:total: ⟧{⟦p:rate⟧ + 1}⟦s: of # all⟧"
        ⟦k:return⟧ sum(items) * (⟦n:1_000⟧ + rate)  ⟦c:# in cents, "roughly"⟧

⟦k:async⟧ ⟦k:def⟧ ⟦p:import_all⟧(source):
    ⟦k:await⟧ source.⟦p:format⟧(⟦n:0xFF⟧)
''',
    "javascript": '''⟦c:// Prices are in cents: "4000" is $40⟧
⟦k:import⟧ fs ⟦k:from⟧ ⟦s:"node:fs"⟧;

⟦c:/* A regular expression
   isn't a // comment */⟧
⟦k:const⟧ address = ⟦r:/https?:\\/\\/[^"'/]+/⟧gi;
⟦k:const⟧ half = ⟦p:width⟧ / 2 / ⟦p:count⟧;
⟦k:let⟧ text = `⟦s:Total ⟧${⟦p:price⟧ * ⟦n:1.5⟧}⟦s: // for "you"⟧`;

⟦k:export⟧ ⟦k:async⟧ ⟦k:function⟧ ⟦p:newOrder⟧(item) {
  ⟦k:if⟧ (!item) ⟦k:throw⟧ ⟦k:new⟧ Error(⟦s:'it\\'s /* empty */'⟧);
  ⟦k:return⟧ item.⟦p:classList⟧ ?? ⟦n:0b1010⟧; ⟦c:// return nothing⟧
}
''',
    "typescript": '''⟦c:/** What a customer "owns". */⟧
⟦k:export⟧ ⟦k:interface⟧ Account<T ⟦k:extends⟧ object> {
  ⟦k:readonly⟧ ⟦p:id⟧: number;
  ⟦p:interfaceName⟧?: string; ⟦c:// optional⟧
}

⟦k:enum⟧ Size { Small = ⟦n:1⟧, Large = ⟦n:20⟧ }

⟦k:const⟧ path = ⟦s:"/* not a comment */"⟧;
⟦k:const⟧ line = `⟦s:size ⟧${⟦p:path⟧}⟦s: is "ready"⟧`;
⟦k:export⟧ ⟦k:function⟧ ⟦p:typed⟧<T>(x: T): T { ⟦k:return⟧ x; }
''',
    "rust": '''⟦c:/* Comments /* can sit inside */ one another */⟧
⟦k:use⟧ std::fmt;

⟦k:pub⟧ ⟦k:struct⟧ Name<⟦p:'a⟧> { ⟦p:r#type⟧: u8, text: &⟦p:'a⟧ str }

⟦k:impl⟧<'a> Name<'a> {
    ⟦k:pub⟧ ⟦k:fn⟧ ⟦p:matcher⟧(&self) -> usize {
        ⟦k:let⟧ raw = r⟦s:#"She said "// hi""#⟧;
        ⟦k:let⟧ one = ⟦s:'"'⟧; ⟦c:// a quote on its own⟧
        ⟦k:match⟧ self.r#type { 0 => ⟦n:1_024⟧, _ => raw.⟦p:len⟧() + ⟦n:0x1f⟧ }
    }
}
''',
    "go": '''⟦k:package⟧ main

⟦k:import⟧ "fmt"

⟦c:// Query keeps its "quotes" and // slashes⟧
⟦k:const⟧ Query = ⟦s:`select "name"
from orders -- // not a comment`⟧

⟦k:func⟧ ⟦p:ranger⟧(rows []⟦p:Row⟧) (total float64) {
	⟦k:for⟧ _, row := ⟦k:range⟧ rows {
		total += row.⟦p:funcs⟧ * ⟦n:1.25⟧ ⟦c:/* tax */⟧
	}
	⟦k:defer⟧ fmt.⟦p:Println⟧(⟦s:"done: \\"now\\""⟧, ⟦s:'\\''⟧, ⟦n:42⟧)
	⟦k:return⟧ total
}
''',
    "java": '''⟦k:package⟧ shop;

⟦c:/** Holds "one" order. */⟧
⟦k:public⟧ ⟦k:final⟧ ⟦k:class⟧ Order ⟦k:extends⟧ ⟦p:Base⟧ {
    ⟦k:private⟧ ⟦k:static⟧ ⟦k:final⟧ String ⟦p:finalPrice⟧ = ⟦s:"40 // dollars"⟧;
    ⟦k:private⟧ String note = ⟦s:"""
        Dear "Ana",
        /* thank you */
        """⟧;

    ⟦k:public⟧ long ⟦p:newest⟧(char mark) { ⟦c:// newest first⟧
        ⟦k:return⟧ mark == ⟦s:'"'⟧ ? ⟦n:1_000L⟧ : ⟦n:0x1F⟧;
    }
}
''',
    "sql": '''⟦c:-- Orders that aren't paid⟧
⟦k:SELECT⟧ c.⟦p:selected_name⟧, SUM(o.amount) ⟦k:AS⟧ total
⟦k:FROM⟧ customers c
⟦k:JOIN⟧ orders o ⟦k:ON⟧ o.customer_id = c.id
⟦k:WHERE⟧ c.city = ⟦s:'St John''s -- north'⟧ ⟦c:/* two quotes
make one */⟧
  ⟦k:AND⟧ o.amount > ⟦n:40.50⟧
⟦k:GROUP⟧ BY c.⟦p:group_id⟧
⟦k:LIMIT⟧ ⟦n:25⟧;
''',
    "bash": '''#!/bin/bash
⟦c:# Pack what's older than a week⟧
days=7
⟦k:for⟧ ⟦p:file⟧ ⟦k:in⟧ *.log; ⟦k:do⟧
  size=${#⟦p:file⟧}
  ⟦k:if⟧ [[ $size -gt 3 ]]; ⟦k:then⟧
    echo ⟦s:'no # comment here'⟧ ⟦c:# but here⟧
    ⟦p:done_file⟧="$HOME⟦s:/it's # fine"⟧
  ⟦k:fi⟧
⟦k:done⟧
cat <<'END'
⟦s:for "you" # still text⟧
END
exit 0
''',
    "css": '''⟦c:/* The shop's "main" colours */⟧
.⟦p:important⟧ > a[href^=⟦s:"https://"⟧] {
  margin: ⟦n:12⟧px auto;
  background: url(⟦s:"/* lamp */.png"⟧);
}

@media (max-width: 700px) {
  .card::after { content: ⟦s:"it's } here"⟧; } ⟦c:/* } */⟧
}
''',
    "html": '''<!doctype html>
⟦c:<!-- The "shop" page <b>isn't</b> ready -->⟧
<p title=⟦s:"a > b, it's <!-- fine -->"⟧>⟦p:class⟧ of 2027, "⟦p:return⟧" by ⟦p:for⟧ free</p>
<style>
  ⟦c:/* inside style */⟧
  .card { width: ⟦n:40⟧px }
</style>
<script>
  ⟦c:// inside script⟧
  ⟦k:const⟧ tag = ⟦s:"<b>bold</b>"⟧;
  ⟦k:if⟧ (tag) ⟦p:show⟧(tag, ⟦n:3⟧);
</script>
''',
}
truth = {}
for lang, marked in CODE.items():
    plain, marks, at = "", [], 0
    for m in re.finditer(r"⟦([csknpr]):(.*?)⟧", marked, re.S):
        plain += marked[at:m.start()]; marks.append([m[1], len(plain), len(plain) + len(m[2])]); plain += m[2]; at = m.end()
    plain += marked[at:]; assert "⟦" not in plain and "⟧" not in plain, lang
    (out / f"{lang}.txt").write_text(plain, encoding="utf-8"); truth[lang] = marks
(out / "truth.json").write_text(json.dumps(truth) + "\n")
