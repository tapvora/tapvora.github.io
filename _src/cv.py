"""Builds the one-page CV PDFs from work.py (same facts as the portfolio).  python3 _src/cv.py   (needs playwright)"""
import html,re,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import work
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent;O=R/"assets/cv";O.mkdir(exist_ok=True);F=(R/"assets/fonts").as_uri()
uz=lambda s:re.sub(r"([OoGg])'",lambda m:m[1]+"ʻ",s).replace("'","ʼ")
def main():
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page()
        for l in("uz","ru","en"):
            f=(lambda s:html.escape(uz(s))) if l=="uz" else html.escape
            w=lambda k:f(work.W[k][l]);base="https://tapvora.github.io"+("" if l=="uz" else "/"+l)
            pr=""
            for x in work.P:
                c=work.CASE[x["id"]];bl="".join(f"<li>{f(z)}</li>" for z in work.CVB[x["id"]][l])
                u=f"{base}/work/{x['id']}.html"
                pr+=f'<article><h3><a href="{u}">{x["title"]}</a><small>{f(x["genre"][l])} · {w("dev" if x.get("dev") else "pausedW" if x.get("bot") else "liveW" if x.get("web") else "live")}</small></h3><ul>{bl}</ul><p class="s">{", ".join(x["stack"])}</p></article>'
            sk="".join(f"<dt>{f(a[l])}</dt><dd>{', '.join(v)}</dd>" for a,v in work.SK if a["en"]!="Platforms")
            li=f'<a href="{work.LINKEDIN}">{work.LINKEDIN.split("//")[-1].replace("www.","").strip("/")}</a>' if work.LINKEDIN else ""
            h=f'''<!DOCTYPE html><html lang="{l}"><meta charset="utf-8"><title>{work.NAME} — CV</title><style>
@font-face{{font-family:H;src:url({F}/sg.woff2);font-weight:300 700;unicode-range:U+0-FF,U+2BB-2BC,U+2000-206F}}@font-face{{font-family:H;src:url({F}/manrope-cyr.woff2);font-weight:300 700;unicode-range:U+400-4FF}}
@font-face{{font-family:B;src:url({F}/inter.woff2);font-weight:300 700;unicode-range:U+0-FF,U+2BB-2BC,U+2000-22FF}}@font-face{{font-family:B;src:url({F}/inter-cyr.woff2);font-weight:300 700;unicode-range:U+400-4FF}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;padding:10mm 14mm 6mm;font:9.6pt/1.36 B;color:#182033}}a{{color:inherit;text-decoration:none}}h1{{font:700 27pt/1 H;letter-spacing:-.035em;margin:0}}.r{{font:600 12pt H;color:#0B7F75;margin:5pt 0 0}}header{{display:grid;grid-template-columns:1fr auto;gap:10mm;align-items:end;border-bottom:1.4pt solid #182033;padding-bottom:5mm}}.c{{display:grid;gap:2pt;text-align:right;font-size:9.6pt}}
.sum{{margin:2.8mm 0;font-size:10.4pt}}h2{{font:700 12.5pt H;margin:0 0 2.5mm}}main{{display:grid;grid-template-columns:1fr 47mm;gap:8mm}}article{{margin-bottom:2.1mm;break-inside:avoid}}h3{{font:700 11.4pt H;margin:0}}h3 small{{font:400 9pt B;color:#59647A;margin-left:7pt}}ul{{margin:2pt 0 1pt;padding-left:11pt}}li{{margin-bottom:1.5pt}}.s{{margin:0;font-size:9pt;color:#59647A}}dl{{margin:0}}dt{{font-weight:600}}dd{{margin:0 0 5pt;color:#38435A}}.ai{{font-size:9.2pt;color:#38435A;margin:0}}</style>
<header><div><h1>{work.NAME}</h1><p class="r">{w("role")}</p></div><div class="c"><span>{w("city")}</span><a href="mailto:tapvora.games@gmail.com">tapvora.games@gmail.com</a><a href="https://t.me/tapvora_admin">t.me/tapvora_admin</a><a href="{base}/portfolio.html">tapvora.github.io/portfolio.html</a>{li}</div></header>
<p class="sum">{w("cvSum")}</p><main><section><h2>{w("projects")}</h2>{pr}</section><aside><h2>{w("skills")}</h2><dl>{sk}</dl><h2>{w("eduT")}</h2><p class="ai" style="margin-bottom:10pt"><b>{w("eduU")}</b><br>{w("eduS")}. {", ".join(f(a[l]) for a,_ in work.EDU)}</p><h2>{w("aiT")}</h2><p class="ai">{w("cvAi")}</p></aside></main>'''
            t=R/"_cv.html";t.write_text(h);g.goto(t.as_uri());g.evaluate("document.fonts.ready");g.emulate_media(media="print")
            o=O/f"Shoxjaxon-Ernazarov-CV-{l}.pdf";g.pdf(path=str(o),format="A4",print_background=True,tagged=True);t.unlink();print(o.name,o.stat().st_size)
        b.close()
main()
