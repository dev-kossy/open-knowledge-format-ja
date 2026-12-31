"use strict";
const $ = q => document.querySelector(q);
const all = q => [...document.querySelectorAll(q)];
const make = (tag, value) => {
  const e = document.createElement(tag);
  e.textContent = value;
  return e;
};

$(".menu").onclick = () => {
  const open = $("#nav").classList.toggle("open");
  $(".menu").setAttribute("aria-expanded", String(open));
};
$("#nav").onclick = () => {
  $("#nav").classList.remove("open");
  $(".menu").setAttribute("aria-expanded", "false");
};

const dialog = $("#lookup");
const query = $("#lookup input");
const results = $("#results");
function search() {
  const q = query.value.toLowerCase().trim();
  const words = q.split(/\s+/);
  results.replaceChildren();
  const found = window.searchData.filter(([title, url, section, text]) => {
    const content = (title + " " + section + " " + text).toLowerCase();
    return words.every(w => content.includes(w));
  });
  if (!found.length) results.append(make("p", "一致する項目がありません。別の言葉でお試しください。"));
  found.sort((a,b) => Number(b[0].toLowerCase().includes(q)) - Number(a[0].toLowerCase().includes(q)));
  for (const [title, url, section, text] of found) {
    const a = document.createElement("a");
    a.href = url;
    a.append(make("small", section), make("b", title));
    const i = Math.max(0, text.toLowerCase().indexOf(words[0]) - 18);
    if (q) a.append(make("span", (i ? "…" : "") + text.slice(i,i+65) + (i+65 < text.length ? "…" : "")));
    a.onclick = () => dialog.close();
    results.append(a);
  }
}
$(".search").onclick = () => {
  query.value = "";
  search();
  dialog.showModal();
  query.focus();
};
$(".look button").onclick = () => dialog.close();
dialog.onclick = e => { if (e.target === dialog) dialog.close(); };
query.oninput = search;
document.addEventListener("keydown", e => {
  if (e.key === "Escape" && $("#nav").classList.contains("open")) $(".menu").click();
  if (dialog.open && e.key === "Enter" && e.target === query) {
    $("#results a")?.click();
    return;
  }
  if (e.target.matches("input,textarea,select") || dialog.open) return;
  if (e.key === "/" || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k")) {
    e.preventDefault();
    $(".search").click();
  }
});

const progressKey = "okf-ja-v03-completed";
let done = new Set();
try {
  const list = JSON.parse(localStorage.getItem(progressKey) || "[]");
  done = new Set(list.filter(n => Number.isInteger(n) && n >= 1 && n <= 15));
} catch {}
function refresh() {
  for (const a of all(".lesson")) {
    if (!done.has(Number(a.dataset.id))) continue;
    a.classList.add("completed");
    a.querySelector("span").textContent = "✓";
    a.querySelector("span").setAttribute("aria-label","完了");
  }
  if ($("#done")) {
    $("#done").textContent = done.size + " / 15 章完了";
    $("progress").value = done.size;
    if (done.size && done.size < 15) {
      const next = $(".lesson:not(.completed)");
      $("#begin").href = next.href;
      $("#begin span").textContent = "続きから学ぶ";
    }
    if (done.size === 15) $("#begin span").textContent = "最初から復習する";
  }
}
refresh();
if ($(".now")) {
  const link = $(".now");
  $("aside").scrollTop = Math.max(0,link.offsetTop - $("aside").clientHeight / 2);
}
for (const button of all("[data-answer]")) {
  button.onclick = () => {
    const quiz = button.closest(".quiz");
    const correct = button.dataset.answer === quiz.dataset.correct;
    for (const b of all("[data-answer]")) {
      b.classList.remove("right","wrong");
      b.setAttribute("aria-pressed", String(button === b));
    }
    button.classList.add(correct ? "right" : "wrong");
    $(".explain").hidden = !correct;
    $(".feedback").textContent = correct ? "正解です。この章を完了しました。" : "もう一度考えてみましょう。";
    if (correct) {
      done.add(Number(quiz.dataset.number));
      try { localStorage.setItem(progressKey,JSON.stringify([...done])); } catch {
        $(".feedback").textContent += " このブラウザには進捗を保存できませんでした。";
      }
      refresh();
    }
  };
}

for (const pre of all("pre")) {
  const btn = make("button", "コピー");
  btn.className = "copy";
  btn.onclick = async () => {
    const code = pre.querySelector("code");
    try {
      await navigator.clipboard.writeText(code.textContent);
      btn.textContent = "コピー済み";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      btn.textContent = "選択しました";
    }
    setTimeout(() => btn.textContent = "コピー",1800);
  };
  pre.prepend(btn);
}

if ($("#filter")) {
  $("#filter").oninput = e => {
    const q = e.target.value.trim().toLowerCase();
    const rows = all("#fields tbody tr");
    rows.forEach(row => row.hidden = !row.textContent.toLowerCase().includes(q));
    $("#noFields").hidden = rows.some(row => !row.hidden);
  };
}

if ($("#file")) {
  const file = $("#file");
  const getSource = path => document.getElementById("src-"+path)?.content.textContent;
  function renderFile() {
    const f = file.value;
    const src = getSource(f);
    $("#source").textContent = src;
    $("#source").scrollTop = 0;
    $("#raw").href = "https://github.com/dev-kossy/open-knowledge-format-ja/blob/main/examples/" + f;
    const links = $("#relations");
    links.replaceChildren();
    const seen = new Set();
    for (const m of src.matchAll(/\[([^\]]+)\]\(([^)\s]+)\)|(?:resource|computation|superseded_by): (\/[^\s,}]+)/g)) {
      const target = m[2] || m[3];
      const root = f.split("/")[0] + "/";
      const path = target.startsWith("/") ? root+target.slice(1) :
        new URL(target, "https://example.org/"+f).pathname.slice(1);
      if (seen.has(path) || !getSource(path)) continue;
      seen.add(path);
      const a = make("a", m[1] || path.slice(root.length));
      a.href = "#file-"+path;
      links.append(a);
    }
  }
  function gotoSource() {
    const hash = location.hash;
    const f = hash.startsWith("#file-") ? hash.slice(6) : "";
    if (getSource(f)) {
      file.value = f;
      renderFile();
      $("#bundle").scrollIntoView();
    }
  }
  file.value = "aoba/index.md";
  file.onchange = () => { location.hash = "file-"+file.value; };
  window.addEventListener("hashchange",gotoSource);
  renderFile();
  gotoSource();

  const editor = $("#concept");
  function generate() {
    const kind = $("#kind").value.trim();
    const title = $("#title").value.trim();
    const text = $("#body").value.trim();
    $("#kind").setCustomValidity(kind ? "" : "種類を入力してください");
    const yaml = ["---", "type: "+JSON.stringify(kind)];
    if (title) yaml.push("title: "+JSON.stringify(title));
    yaml.push("---", "");
    if (title) yaml.push("# "+title, "");
    $("#output").textContent = kind ? yaml.join("\n") + "\n" + text + "\n" : "種類を入力してください。";
  }
  editor.oninput = generate;
  editor.onsubmit = e => {
    e.preventDefault();
    generate();
    if (!editor.reportValidity()) return;
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([$("#output").textContent],{type:"text/markdown;charset=utf-8"}));
    a.download = "concept.md";
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href),1000);
  };
  generate();

  function estimate() {
    const [changed,human,machine,stale,now] = all("#events input").map(e => e.valueAsNumber);
    const verdict = $(".verdict");
    if (!Number.isFinite(changed) || !Number.isFinite(now) || changed > now) {
      verdict.textContent = "最終変更日と判定日を入力してください。判定日には最終変更日以降の日付を指定します。";
      return;
    }
    const current = time => time >= changed && time <= now;
    const tier = current(human) ? "human-reviewed" : current(machine) ? "machine-confirmed" : "unverified";
    const freshness = !Number.isFinite(stale) ? "見直し期限は未設定です。" : now >= stale ? "見直し期限を迎えたため、再確認が必要です。" : "見直し期限はまだ先です。";
    const why = current(human) ? "担当者が、現在の内容を確認しています。" :
      current(machine) ? "現在の内容を確認したのは自動処理だけです。" : "現在の内容については、まだ確認の記録がありません。";
    verdict.replaceChildren(make("b", tier), make("p",why),make("strong",freshness),make("p","最終変更日から判定日までの確認記録をもとに判定しています。"));
  }
  $("#events").oninput = estimate;
  $("#events").onreset = () => setTimeout(estimate,0);
  estimate();
}
