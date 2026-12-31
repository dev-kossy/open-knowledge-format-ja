"""Render the Japanese guide as static files that work on a GitHub project site."""
import html
import json
import os
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
REPO = "https://github.com/dev-kossy/open-knowledge-format-ja"
SPEC = "https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md"
PARTS = [
    ("OKFを知る", "Introduction", "book", (1, 2)),
    ("まず試す", "Quick Start", "terminal", (3, 4)),
    ("基本仕様を理解する", "Core Concepts", "layers", (5, 6)),
    ("知識の信頼性を管理する", "Trust & Lifecycle", "shield", (7, 8, 9)),
    ("Pythonで実装する", "Implementation", "code", (10, 11)),
    ("AIと連携する", "AI Integration", "spark", (12, 13)),
    ("実務に応用する", "Practical Examples", "box", (14, 15)),
]
ICONS = {
    "book": "M12 6C8 3 5 3 2 4v15c3-1 6-1 10 1 4-2 7-2 10-1V4c-3-1-6-1-10 2v14",
    "terminal": "M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2M6 9l3 3-3 3m6 0h5",
    "layers": "m12 2 10 5-10 5L2 7zM2 12l10 5 10-5M2 17l10 5 10-5",
    "code": "m7 7-5 5 5 5m10-10 5 5-5 5M14 3l-4 18",
    "shield": "m12 2 9 4v5c0 5-4 9-9 11-5-2-9-6-9-11V6zM8 12l3 3 5-6",
    "spark": "M10 4Q10 13 1 13Q10 13 10 22Q10 13 19 13Q10 13 10 4ZM19 2v6m-3-3h6",
    "box": "m12 2 10 5v10l-10 5-10-5V7zM2 7l10 5 10-5m-10 5v10M7 4.5l10 5",
    "search": "M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0m-2 5 6 6",
    "arrow": "M4 12h16m-6-6 6 6-6 6", "back": "M20 12H4m6-6-6 6 6 6",
    "up": "M5 19 19 5M6 5h13v13", "next": "m9 6 6 6-6 6",
    "close": "M6 6l12 12M18 6 6 18", "menu": "M3 5h18M3 12h18M3 19h18",
    "copy": "M9 9h12v12H9zM15 6V3H3v12h3",
    "download": "M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5",
}
esc = html.escape


def icon(key, size=18):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICONS[key]}"/></svg>'


def lesson_url(n):
    return f"lesson-{n:02}.html"


def read(name):
    return Path(name).read_text(encoding="utf-8")


def write(name, text):
    Path(name).write_text(text, encoding="utf-8")


def render(text):
    out = markdown.markdown(text, extensions=["fenced_code", "tables", "sane_lists"])
    out = re.sub(r'href="(\d\d)\.md"', r'href="lesson-\1.html"', out)
    out = out.replace('href="../examples/', 'href="lab.html#file-')
    out = re.sub(r'href="\.\./(scripts/.+?)"', rf'href="{REPO}/blob/main/\1"', out)
    out = out.replace('href="../', 'href="')
    out = out.replace('<table>', '<div class="tabwrap"><table>').replace('</table>', '</table></div>')
    return out


def plain(text):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", text))).strip()


def page(name, title, description, content, active="course"):
    nav = "".join(f'<a href="{url}" class="{"active" if key == active else ""}">{label}</a>'
                  for key, url, label in [("course", "index.html#course", "学習コース"), ("lab", "lab.html", "実習ラボ"), ("ref", "reference.html", "リファレンス")])
    github = '<svg viewBox="0 0 24 24" width="21" height="21" fill="currentColor" aria-hidden="true"><path d="M12 .7A11.55 11.55 0 0 0 8.35 23.2c.58.1.79-.25.79-.56v-2.16c-3.22.7-3.9-1.37-3.9-1.37-.53-1.34-1.29-1.7-1.29-1.7-1.05-.72.08-.71.08-.71 1.16.08 1.77 1.2 1.77 1.2 1.04 1.77 2.7 1.26 3.36.96.11-.75.41-1.26.74-1.55-2.57-.29-5.27-1.28-5.27-5.71 0-1.26.45-2.3 1.19-3.1-.12-.29-.51-1.47.11-3.06 0 0 .98-.31 3.18 1.18a11.13 11.13 0 0 1 5.79 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.24 2.77.12 3.06.74.8 1.19 1.84 1.19 3.1 0 4.44-2.71 5.41-5.29 5.7.42.36.79 1.07.79 2.15v3.19c0 .31.21.67.79.56A11.55 11.55 0 0 0 12 .7Z"/></svg>'
    write(name, f"""<!doctype html>
<html lang="ja"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | OKF 日本語ガイド</title>
<meta name="description" content="{esc(description)}">
<link rel="icon" href="web/mark.svg"><link rel="stylesheet" href="web/site.css">
<script defer src="web/search-data.js"></script><script defer src="web/site.js"></script>
</head><body>
<a href="#main" class="skip">本文へ移動</a>
<header><div class="wrap head"><a href="index.html" class="brand"><img alt="" width="34" height="34" src="web/mark.svg"><b>OKF</b><span>日本語ガイド</span></a>
<nav id="nav" aria-label="メイン">{nav}</nav>
<div class="actions"><button class="search" aria-label="サイト内検索">{icon("search")}<span>検索する</span><kbd>/</kbd></button><a class="github" href="{REPO}" aria-label="GitHub リポジトリ">{github}</a><button class="menu" aria-label="メニュー" aria-controls="nav" aria-expanded="false">{icon("menu",23)}</button></div>
</div></header>
<main id="main">{content}</main>
<footer><div class="wrap"><span>OKF 日本語ガイド <small>非公式教材 · v0.3</small></span><a href="{SPEC}">公式仕様 {icon("up",14)}</a><a href="{REPO}">GitHub {icon("up",14)}</a></div></footer>
<dialog id="lookup" aria-label="サイト内検索"><div class="look">{icon('search',22)}<input type="search" placeholder="キーワードで検索…" aria-label="キーワード"><button aria-label="閉じる">{icon('close',22)}</button></div><div id="results" aria-live="polite"></div></dialog>
</body></html>
""")


lessons = {}
data = []
for i, (title, sub, symbol, ids) in enumerate(PARTS, 1):
    for n in ids:
        source = read(f"lessons/{n:02}.md")
        h, content = source.split("\n\n", 1)
        body, quiz = content.split("## 確認問題\n\n")
        question, choices, solution = quiz.split("\n\n", 2)
        answer = int(re.search(r"正解は(\d)", solution).group(1))
        explanation = solution.split("\n\n")[1].split("** ")[1]
        options = "".join(f'<button data-answer="{k}"><b>{k}</b>{esc(v[3:])}</button>' for k, v in enumerate(choices.splitlines(), 1))
        test = f"""<section class="quiz" data-number="{n}" data-correct="{answer}">
<h2>確認問題</h2><p>{esc(question)}</p><div class="options">{options}</div>
<div class="feedback" role="status"></div><div class="explain" hidden>{render(explanation)}</div>
<noscript>{render('正解は' + str(answer) + 'です。' + explanation)}</noscript></section>"""
        # Chapter navigation lives below the quiz on the web.
        markup = render(re.sub(r'　／　\[次章へ\]\(\d\d\.md\)', '', body))
        lessons[n] = (h[2:], markup, test)
        data.append([h[2:], lesson_url(n), f"第{n}章 · {title}", plain(markup)])


def entry(n, current=0):
    return f'<a class="lesson {"now" if n == current else ""}" href="{lesson_url(n)}" data-id="{n}"><span>{n:02}</span>{lessons[n][0]}{icon("next",15)}</a>'


def sidebar(current):
    parts = ""
    for i, (title, sub, symbol, ids) in enumerate(PARTS, 1):
        parts += f'<div><b>{i:02}　{title}</b>{"".join(entry(n, current) for n in ids)}</div>'
    return f'<aside><a href="index.html#course">{icon("back",16)} コース一覧</a>{parts}</aside>'


cards = ""
for i, (title, sub, symbol, ids) in enumerate(PARTS, 1):
    cards += f"""<section class="card"><div class="cardtitle"><div class="badge">{icon(symbol,25)}</div>
<div><span class="mono">PART {i:02}</span><h3><a href="{lesson_url(ids[0])}">{title}</a></h3></div><small>{len(ids)} 章</small></div>
{"".join(entry(n) for n in ids)}</section>"""
    for n in ids:
        h, markup, quiz = lessons[n]
        prev = lesson_url(n-1) if n > 1 else "index.html#course"
        nxt = lesson_url(n+1) if n < len(lessons) else "reference.html"
        page(lesson_url(n), h, plain(markup)[:125], f"""
<div class="wrap layout">{sidebar(n)}<article class="prose">
<a class="crumb" href="index.html#course">学習コース</a>　/　{title}
<div class="mono eyebrow">PART {i:02}　/　LESSON {n:02}</div><h1>{h}</h1>
{markup}{quiz}
<div class="pager"><a class="button" href="{prev}">{icon("back")} {"前の章" if n > 1 else "コース一覧"}</a><a class="button primary" href="{nxt}">{"次の章へ" if n < len(lessons) else "リファレンスへ"}{icon("arrow")}</a></div>
</article></div>""")

page("index.html", "Open Knowledge Format 入門", "エンジニアとAI開発者のためのOKF v0.3日本語ガイドです。業務知識をMarkdownとYAMLで記述し、Pythonで文書を読み書きする方法を学びます。", f"""
<section class="hero"><div class="wrap intro">
<div class="heroText"><div class="mono label"><i></i>DEVELOPER GUIDE <span>v0.3</span></div>
<h1>Open Knowledge<br>Format <em>入門</em></h1>
<p>OKFは、人とAIが業務知識を共有するための仕様です。<br class="wide">文書の書き方からPythonでの実装まで、順を追って解説します。</p>
<div class="buttons"><a href="lesson-01.html" id="begin" class="button primary"><span>学習を始める</span>{icon('arrow',19)}</a><a href="lab.html" class="button">{icon('terminal',20)}実習ラボを開く</a></div></div>
<img class="heroArt" alt="Markdown、YAML、リンクを重ねて知識を表す構造図" width="560" height="410" src="web/stack.svg">
</div></section>
<section class="wrap curriculum" id="course">
<div class="sectionTitle"><div><h2>学習コース</h2><span>全7部・15章</span></div>
<div class="meter"><span id="done">0 / 15 章完了</span><progress value="0" max="15" aria-label="完了した章"></progress></div></div>
<div class="cards">{cards}<a href="reference.html" class="refcard">{icon("book",26)}<h3>リファレンス</h3><p>フィールド一覧・用語集・仕様の原文・FAQ</p>{icon("arrow",22)}</a></div>
<p class="hint">確認問題に正解すると、このブラウザに進捗が保存されます。</p></section>""")

ref = read("lessons/reference.md").split("\n## ")[1:]
anchors = ["fields", "glossary", "spec", "version", "faq", "samples"]
reference = ""
nav = ""
for a, part in zip(anchors, ref, strict=True):
    title, md = part.split("\n", 1)
    nav += f'<a href="#{a}">{title}</a>'
    filt = '<input id="filter" type="search" placeholder="フィールド名や意味で絞り込む" aria-label="フィールドを絞り込む"><p id="noFields" hidden>該当するフィールドがありません。</p>' if a == "fields" else ""
    reference += f'<section id="{a}"><h2>{title}</h2>{filt}{render(md)}</section>'
    data.append([title, f"reference.html#{a}", "リファレンス", plain(render(md))])
page("reference.html", "リファレンス", "OKFのフィールド一覧、用語、仕様の解説、バージョンの違いとFAQ。", f"""
<div class="wrap layout"><aside class="refnav"><b>このページの内容</b>{nav}</aside><article class="prose ref">
<div class="mono eyebrow">OKF v0.3　/　REFERENCE</div><h1>リファレンス</h1><div class="mobilelinks">{nav}</div>{reference}</article></div>""", "ref")

# Sources shown as escaped text, without executing or rendering embedded markup.
files = []
for p in sorted(Path("examples").rglob("*")):
    if p.is_file() and p.suffix in (".md", ".py", ".sql", ".csv", ".txt"):
        files.append(p.relative_to("examples").as_posix())
options = "".join(f'<option value="{f}">{f}</option>' for f in files)
sources = "".join(f'<template id="src-{f}">{esc(read("examples/"+f))}</template>' for f in files)
lab = f"""
<div class="wrap lab"><div class="mono eyebrow">HANDS-ON LAB</div><h1>実習ラボ</h1>
<p>文書の例を読んだり、自分で書いたりしながら、OKFの仕組みを確かめましょう。入力した内容はブラウザ内でのみ処理します。</p>
<div class="tabs"><a href="#bundle">サンプルを読む</a><a href="#editor">文書を作る</a><a href="#trust">信頼段階を確かめる</a></div>
<section id="bundle"><h2>サンプルを読む</h2>
<p>第2部では、架空の書店「青葉書店」の日報を扱います。まずは <code>aoba/index.md</code> を開き、文書の下にある「指標」から売上の定義をたどってみましょう。第15章の解答例は <a href="#file-retry/index.md">注文APIの手順書</a> です。</p>
<div class="filebar"><select id="file" aria-label="表示するファイル">{options}</select><a href="visualizer.html">青葉書店のグラフ {icon("up",16)}</a></div>
<pre><code id="source"></code></pre><div class="filebar"><div id="relations"></div><a id="raw" href="{REPO}/tree/main/examples">GitHub で見る {icon("up",15)}</a></div>{sources}</section>
<section id="editor"><h2>文書を作る</h2><p>種類、タイトル、本文を入力すると、Markdownのプレビューが更新されます。「Markdownを保存」を押すと、文書を <code>concept.md</code> という名前でダウンロードします。</p>
<div class="workbench"><form id="concept"><label>種類（type）<input id="kind" value="Playbook" required></label><label>タイトル<input id="title" value="再試行の手順"></label><label>本文<textarea id="body" rows="4">最初の注文と同じ冪等キーを使う場合に限り、1回だけ再試行する。</textarea></label>
<button class="button primary" type="submit">{icon('download')} Markdownを保存</button></form>
<pre><code id="output"></code></pre></div></section>
<section id="trust"><h2>信頼段階を確かめる</h2><p>最終変更日を4月6日に変えて、信頼段階がどう変わるかを見てみましょう。次に、判定日を6月30日に戻し、再確認が必要かどうかを確かめてください。日付はすべて午前0時（UTC）として扱います。</p>
<div class="workbench"><form id="events"><label>最終変更日<input required type="date" id="changed" value="2026-04-03"></label><label>担当者の確認日（省略可）<input type="date" id="human" value="2026-04-05"></label><label>自動確認日（省略可）<input type="date" id="machine" value="2026-04-04"></label><label>見直し期限（省略可）<input type="date" id="stale" value="2026-07-01"></label><label>判定日<input type="date" required id="now" value="2026-07-01"></label>
<button class="button" type="reset">初期値に戻す</button></form><div class="verdict" role="status"></div></div></section>
</div>"""
page("lab.html", "実習ラボ", "OKFのサンプルを読み、自分で文書を書いてみましょう。日付を変えると、確認履歴が信頼段階にどう影響するかがわかります。", lab, "lab")
for anchor, title, body in [("bundle", "サンプルを読む", "バンドル 青葉書店 API 再試行 グラフ"), ("editor", "文書を作る", "Markdown エディター ダウンロード"), ("trust", "信頼段階を確かめる", "鮮度 trust tier stale_after")]:
    data.append([title, "lab.html#"+anchor, "実習ラボ", body])
write("web/search-data.js", "window.searchData = "+json.dumps(data, ensure_ascii=False, indent=1)+";\n")
