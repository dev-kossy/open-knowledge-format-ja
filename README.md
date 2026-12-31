# Open Knowledge Format 日本語ガイド

エンジニアやAI開発者を対象に、Open Knowledge Format（OKF）v0.3の使い方を日本語で解説する非公式のガイドです。

注文APIがタイムアウトしたとき、何回まで再試行してよいでしょうか。社内の手順書を検索すると、ある文書には「3回まで」、別の文書には「1回まで」と書かれています。こんなとき、AIエージェントは何を手がかりに現行の手順を見分ければよいのでしょうか。

OKFは、データやシステムに関する知識を人とプログラムが共有するための公開仕様です。説明はMarkdownで書き、文書の種類や出典、確認履歴はファイルの冒頭にYAMLで記します。第1章では、古い手順書を残したまま、読者を現行版に案内する方法を紹介します。

[学習サイトを開く](https://dev-kossy.github.io/open-knowledge-format-ja/) · [公式仕様 v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md)

## 学習の目標

- どんな課題にOKFが役立つかを説明し、自分のプロジェクトに必要か判断する。
- 関連する文書をまとめ、定義の根拠や確認履歴をたどれるようにする。
- PythonでOKF文書を読み書きし、AIエージェントが根拠に沿って回答しているかを確かめる。

Markdown、YAML、Git、プログラミングの基礎を前提とします。OKFの予備知識は不要です。

## カリキュラム

| 部 | テーマ | 学ぶこと |
| --- | --- | --- |
| 1 | Introduction · OKFを知る | 設計思想、適用範囲、RAG・MCP・Agent Skillsとの関係 |
| 2 | Quick Start · まず試す | 最小の文書、バンドル、リンク、AIでの読み取りと可視化 |
| 3 | Core Concepts · 基本仕様 | コンセプトID、パス解決、拡張、目次、更新履歴、適合性 |
| 4 | Trust & Lifecycle · 知識の信頼性 | 出典、信頼段階、鮮度、廃止と置換、計算の実行検証 |
| 5 | Implementation · Pythonで実装する | Consumer、Producer、グラフ、検査、公式実装の読み方 |
| 6 | AI Integration · AIと連携する | 公式スキル、検索とツール連携、回答の評価、更新の運用 |
| 7 | Practical Examples · 実務に応用する | 開発、API、データ、業務、複数エージェントへの応用と総合演習 |

OKFの背景から知りたい方は第1部へ、まず文書を書いてみたい方は第2部へ進んでください。

### 目的から選ぶ

- [第1章から学ぶ](https://dev-kossy.github.io/open-knowledge-format-ja/lesson-01.html) · [第2部のクイックスタート](https://dev-kossy.github.io/open-knowledge-format-ja/lesson-03.html)
- [ブラウザで実習する](https://dev-kossy.github.io/open-knowledge-format-ja/lab.html) · [リファレンスで仕様を調べる](https://dev-kossy.github.io/open-knowledge-format-ja/reference.html)
- [GitHubで原稿を読む](lessons/01.md) · [Pythonの実装例](scripts/demo.py) · [総合演習](lessons/15.md)

## 第2部以降で使う演習データ

架空の書店で、レジ担当者と経理担当者が同じ日の売上を集計したところ、300円の差が出ました。第2部では、この差が生じた理由を手がかりに、売上の定義を文書にまとめます。その後、根拠となる業務規則や集計用のSQLを結び付けて、[青葉書店のバンドル](examples/aoba/index.md)を作り上げます。

完成例の検査と集計にはPython 3.10以上を使います。外部APIの契約や課金設定は必要ありません。Windowsでは `.venv/bin/python` を `.venv\Scripts\python.exe` に置き換えてください。

```bash
git clone https://github.com/dev-kossy/open-knowledge-format-ja.git
cd open-knowledge-format-ja
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python third_party/okf/validate.py examples/aoba --strict --now 2026-04-10T15:00:00Z
.venv/bin/python examples/aoba/tools/run.py 2026-04-10
```

上のコマンドでは、検証ツールが11ファイルを検査します。エラーと警告がともに0件で、最後に日別純売上が1,700円と表示されれば成功です。

## 教材を編集する

本文を修正するには、[lessons/](lessons/) にあるMarkdown原稿を編集します。各章の「確認問題」に書いた選択肢と解説は、そのままサイトのクイズに反映されます。スタイルシートとJavaScriptは [web/](web/) にあります。

原稿を編集したら、先ほど作成した仮想環境で次のコマンドを実行してください。

```bash
.venv/bin/python scripts/build.py
.venv/bin/python scripts/check.py
.venv/bin/python -m http.server 8000 --bind 127.0.0.1
```

[ローカルのトップページ](http://127.0.0.1:8000/)で表示を確認してから、原稿と一緒に、生成されたHTMLと検索データをコミットします。第4章のグラフは自動更新されません。青葉書店のサンプルを変更した場合は、グラフの内容も確認してください。

GitHub Pagesの公開元は `gh-pages` ブランチのルートです。公開時は、動作を確認した `main` のコミットに `gh-pages` を合わせます。

## 参照元とライセンス

[公式リポジトリ](https://github.com/open-knowledge-format/open-knowledge-format)の [dfef2d1](https://github.com/open-knowledge-format/open-knowledge-format/tree/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1) を参照しています。[検証ツール](third_party/okf/validate.py)は同版の `skills/okf-generate/scripts/validate.py` を変更せず収録しています。Copyright 2026 Google LLC. [Apache License 2.0](third_party/okf/LICENSE.md) が適用されます。

[グラフ](visualizer.html)は同じ版の公式ビューアの生成結果をもとに、日本語の操作項目、レイアウト、配色、内部リンク、依存ライブラリの参照を変更しています。上記のApache License 2.0が適用されます。表示には [Cytoscape.js 3.28.1](third_party/cytoscape/LICENSE) と [Marked 12.0.0](third_party/marked/LICENSE.md) を同梱しています。
