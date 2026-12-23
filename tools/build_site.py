#!/usr/bin/env python3
"""把 wiki/ 轉成可瀏覽的靜態網頁（wiki-site/）並產生首頁 index.html，供 GitHub Pages 使用。
只做格式轉換，不改內容。用法：python tools/build_site.py（需要 pip install markdown）"""
import os, re, glob, html, markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/g167114005/emm-ich-wiki"
DOI = "https://doi.org/10.1038/s41746-025-02007-0"
CSS = """:root{--bg:#F6F3EC;--ink:#1A2331;--mut:#5A6475;--rule:#D8D2C5;--acc:#902626;--warn:#B3432A;--card:#FFFDF8}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.8 "Noto Sans TC","PingFang TC","Microsoft JhengHei",system-ui,sans-serif}
header{border-bottom:1px solid var(--rule);background:var(--card)}header div,main{max-width:860px;margin:0 auto;padding:14px 24px}
header a{margin-right:18px;font-weight:600}main{padding-top:28px;padding-bottom:80px}a{color:var(--acc)}
h1{font-size:30px;line-height:1.3;margin:.2em 0 .6em}h2{font-size:21px;margin:1.8em 0 .5em;padding-bottom:4px;border-bottom:2px solid var(--rule)}h3{font-size:18px;margin:1.4em 0 .3em}
table{border-collapse:collapse;width:100%;font-size:15px;margin:1em 0;display:block;overflow-x:auto}th,td{border:1px solid var(--rule);padding:6px 10px;text-align:left;vertical-align:top}th{background:var(--card)}
img{max-width:100%;height:auto;display:block;margin:16px 0 4px;border:1px solid var(--rule);border-radius:6px;background:#fff}
.meta{font-size:14px;color:var(--mut);background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:10px 16px;margin-bottom:8px}.meta b{color:var(--ink)}
.cite{font:12.5px ui-monospace,Consolas,monospace;color:var(--mut);background:var(--card);border:1px solid var(--rule);border-radius:4px;padding:0 5px;white-space:nowrap}
blockquote{margin:1em 0;padding:8px 16px;border-left:4px solid var(--warn);background:var(--card)}code{background:var(--card);border:1px solid var(--rule);border-radius:4px;padding:0 4px;font-size:.9em}
figure{margin:20px 0}figcaption{font-size:14px;color:var(--mut)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin:24px 0}.cards a{display:block;background:var(--card);border:1px solid var(--rule);border-top:5px solid var(--acc);border-radius:8px;padding:18px 20px;text-decoration:none;color:var(--ink)}
.cards b{display:block;font-size:20px;color:var(--acc);margin-bottom:4px}.cards span{font-size:15px;color:var(--mut)}
@media (max-width:600px){body{font-size:16px}h1{font-size:25px}header div,main{padding-left:16px;padding-right:16px}}"""


def page(title, body, up=""):
    nav = (f'<header><div><a href="{up}index.html">首頁</a><a href="{up}wiki-site/story.html">三分鐘看懂</a>'
           f'<a href="{up}wiki-site/index.html">Wiki 目錄</a><a href="{REPO}">GitHub</a></div></header>')
    return (f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title>'
            f'<style>{CSS}</style></head><body>{nav}<main>{body}</main></body></html>')


def main():
    out = os.path.join(ROOT, "wiki-site"); os.makedirs(out, exist_ok=True)
    files = {os.path.splitext(os.path.basename(p))[0]: p
             for p in glob.glob(os.path.join(ROOT, "wiki", "**", "*.md"), recursive=True)}
    titles = {}
    for name, p in files.items():
        text = open(p, encoding="utf-8").read()
        m = re.search(r"^title:\s*(.+)$", text, re.M)
        titles[name] = m.group(1).strip() if m else name
    for name, p in files.items():
        text = open(p, encoding="utf-8").read(); meta = ""
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if m:
            kv = [l.split(":", 1) for l in m.group(1).splitlines() if ":" in l]
            shown = [(k.strip(), v.strip()) for k, v in kv if k.strip() not in ("title", "type")]
            if shown:
                meta = '<div class="meta">' + "　".join(f"<b>{html.escape(k)}</b> {html.escape(v)}" for k, v in shown) + "</div>"
            text = text[m.end():]
        text = re.sub(r"\[\[([^\]]+)\]\]",
                      lambda x: f"[{titles.get(x.group(1), x.group(1)).split('：')[0]}]({x.group(1)}.html)" if x.group(1) in files else x.group(1),
                      text)
        text = re.sub(r"(?<!\[)\[([a-z0-9]+), (p\.\d+|摘要|全文)\](?![\](])", r'<span class="cite">\1 \2</span>', text)
        text = text.replace("[calc]", '<span class="cite">自行重算</span>')
        body = markdown.markdown(text, extensions=["tables", "sane_lists"])
        body = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" ?/?></p>',
                      r'<figure><img alt="\1" src="\2"><figcaption>\1</figcaption></figure>', body)
        h1 = re.search(r"<h1>(.*?)</h1>", body, re.S)
        open(os.path.join(out, name + ".html"), "w", encoding="utf-8").write(
            page(re.sub("<.*?>", "", h1.group(1)) if h1 else name, meta + body, "../"))
    home = f"""<h1>誰來監督看腦出血的 AI？</h1>
<p>EMM 論文評讀 Wiki｜北醫 臨床醫學研究所博士班 一年級 鄭為遠</p>
<p>論文：Fang Z, et al. <i>Automated real-time assessment of intracranial hemorrhage detection AI using an ensembled monitoring model (EMM).</i>
npj Digital Medicine 2025;8:608（CC BY-NC-ND 4.0）。<a href="{DOI}">原文連結</a></p>
<p>一組子模型替黑盒子 AI 亮信心燈號。這個 Wiki 整理它怎麼做、什麼時候有用，以及<b>燈號全綠、答案卻錯</b>的那 138 例。每個數字都標到原文頁碼或出處。</p>
<table><tr><th>主模型</th><th>五個子模型</th><th>有出血</th><th>沒出血</th></tr>
<tr><td>對</td><td>全部同意</td><td>632</td><td>847</td></tr><tr><td>對</td><td>未全部同意</td><td>151</td><td>697</td></tr>
<tr><td>錯</td><td>未全部同意</td><td>415</td><td>39</td></tr><tr style="background:#F7ECEB"><td><b>錯</b></td><td><b>全部同意</b></td><td><b>117</b></td><td><b>21</b></td></tr></table>
<p style="color:var(--mut);font-size:15px">個案數取自原文 p.2–3；資料出血比例 45%，高於一般臨床。</p>
<div class="cards">
<a href="wiki-site/story.html"><b>三分鐘看懂</b><span>問題、做法、結果，不用術語。</span></a>
<a href="wiki-site/fang2025.html"><b>論文頁</b><span>研究設計、結果、XAI 與評讀。</span></a>
<a href="wiki-site/silent-failures.html"><b>沉默的失敗</b><span>AI 犯的錯，將近四分之一監測也沒抓到。</span></a>
<a href="wiki-site/hidden-sensitivity.html"><b>回推的敏感度</b><span>由個案數重算，主模型漏掉約四成出血。</span></a>
<a href="wiki-site/related-evidence.html"><b>相關研究</b><span>腦出血 AI 在真實世界的表現與監測。</span></a>
<a href="wiki-site/skills-workflow.html"><b>SKILL.md 流程</b><span>這個 Wiki、簡報與評讀怎麼自動化。</span></a>
</div>
<p style="color:var(--mut);font-size:15px">書目與摘要取自 PubMed。原文授權不允許改作，本站不轉載原文圖片。內容由 AI 協助產生，評讀為報告者觀點。<a href="wiki-site/index.html">完整目錄</a>｜<a href="wiki-site/log.html">建置紀錄</a></p>"""
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page("EMM 腦出血 AI 監測 Wiki", home))
    open(os.path.join(ROOT, ".nojekyll"), "w").write("")
    print("wiki-site:", len(files), "頁；index.html")


if __name__ == "__main__":
    main()
