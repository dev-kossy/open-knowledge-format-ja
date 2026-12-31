"""手元の青葉書店の例専用。OKF汎用パーサーではありません。"""
import argparse
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / "third_party/okf"))
from validate import as_list, parse_timestamp, prose_lines, split_frontmatter  # noqa: E402

SAMPLE = BASE / "examples/aoba"
OUTPUT = BASE / "work/answer"


def read_bundle(root):
    root = root.resolve()
    docs = {}
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if path.name in {"index.md", "log.md"} or not path.resolve().is_relative_to(root):
            continue
        state, meta, body, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        if state not in ("absent", "ok"):
            raise ValueError(f"{rel}: {state}")
        kind = meta.get("type")
        if isinstance(kind, str) and kind.strip():
            docs[rel.with_suffix("").as_posix()] = (meta, body)
    return docs


def trust(meta):
    # 入力は公式ツールで検査した教材の記録に限定する。
    changed = parse_timestamp(meta.get("generated", {}).get("at"))
    actors = set()
    for event in as_list(meta.get("verified")):
        if not isinstance(event, dict):
            continue
        at, by = parse_timestamp(event.get("at")), event.get("by")
        if at and by and (not changed or at >= changed):
            actors.add(by)
    if any(actor.startswith("human:") for actor in actors):
        return "human-reviewed"
    return "machine-confirmed" if actors else "unverified"


def targets(meta, body):
    for _, line in prose_lines(body):
        yield from re.findall(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)", line)
    for key in ("resource", "superseded_by", "computation"):
        yield meta.get(key)
    for key in ("executor", "attester"):
        yield meta.get(key, {}).get("resource")
    for source in as_list(meta.get("sources")):
        yield source.get("resource")


def graph(root, docs):
    root = root.resolve()
    edges = set()
    for concept, (meta, body) in docs.items():
        for target in targets(meta, body):
            if not target or re.search(r"\s", target):
                continue
            uri = urlsplit(target)
            if uri.scheme or uri.netloc:
                continue
            base = root if uri.path.startswith("/") else (root / concept).parent
            path = (base / unquote(uri.path).lstrip("/")).resolve()
            if not path.is_relative_to(root) or path.suffix != ".md":
                continue
            other = path.relative_to(root).with_suffix("").as_posix()
            if other in docs and other != concept:
                edges.add((concept, other))
    return sorted(edges)


def produce():
    # 元のバンドルや既存の解答は変更しない。
    if OUTPUT.exists():
        raise SystemExit("work/answer は既に存在します。作成済みの解答を確認してください。")
    shutil.copytree(SAMPLE, OUTPUT, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    meta = {
        "type": "Metric",
        "title": "日別販売件数",
        "description": "その日の販売件数。何冊売れても、会計が1回なら1件と数える。",
        "status": "draft",
        "sources": [{"id": "rule", "resource": "/policies/sales.md"}],
        "x-aoba-unit": "件",
    }
    body = """# 日別販売件数

[レジ記録](../tables/register.md)を営業日で絞り、`kind` が `sale` の行を数える。
返金や取り消しは件数に含めない。何冊まとめて購入しても、会計が1回なら1件と数える。[^rule]

[^rule]: [営業日ごとの集計規則](../policies/sales.md)
"""
    front = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    (OUTPUT / "metrics/count.md").write_text(f"---\n{front}---\n\n{body}", encoding="utf-8")
    with (OUTPUT / "metrics/index.md").open("a", encoding="utf-8") as index:
        index.write("* [日別販売件数](count.md) - その日の販売件数。何冊売れても、会計が1回なら1件と数える。\n")
    print("日別販売件数の下書き metrics/count.md を作成しました。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["list", "graph", "produce"])
    parser.add_argument("--answer", action="store_true", help="作成した解答を読む")
    args = parser.parse_args()
    if args.action == "produce":
        return produce()
    root = OUTPUT if args.answer else SAMPLE
    if not root.is_dir():
        parser.error("先に produce を実行してください。")
    docs = read_bundle(root)
    if args.action == "graph":
        edges = graph(root, docs)
        for source, target in edges:
            print(source, "->", target)
        print(f"{len(docs)} concepts / {len(edges)} edges")
    else:
        for concept, (meta, _) in docs.items():
            print(concept, meta["type"], meta.get("status") or "stable", trust(meta))


if __name__ == "__main__":
    main()
