# Open Knowledge Format 日本語ガイド

**エンジニア・AI開発者向けの、OKF v0.3 非公式学習教材です。**

AIエージェントに社内の資料を読ませたとき、古い仕様書と現行の仕様書をどう見分けるでしょうか。集計結果を返したとき、どの定義に基づき、誰がそれを確認し、どの計算を実行したのかをどうたどれるでしょうか。

Open Knowledge Format（OKF）は、データやシステムについての知識を、YAMLフロントマター付きのMarkdownファイルとディレクトリで共有する公開仕様です。人が読む説明と、プログラムが処理できる種類・出典・確認履歴などを一緒に管理できます。

[学習サイトを開く](https://dev-kossy.github.io/open-knowledge-format-ja/) · [公式仕様 v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md)

## この教材でできるようになること

- どんな課題にOKFが役立つかを説明し、自分のプロジェクトに必要か判断する。
- 知識をファイルに分割し、根拠と確認履歴をたどれるバンドルを作る。
- Pythonで知識を読み書きし、検証とAIエージェントによる利用を設計する。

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

初めての方は第1部から、動く例を見たい方は第2部から進めてください。教材中の例と運用上の提案は、公式仕様で定められた要件と区別して説明します。

### 目的から選ぶ

- [第1章から学ぶ](https://dev-kossy.github.io/open-knowledge-format-ja/lesson-01.html) · [第2部のクイックスタート](https://dev-kossy.github.io/open-knowledge-format-ja/lesson-03.html)
- [ブラウザで実習する](https://dev-kossy.github.io/open-knowledge-format-ja/lab.html) · [リファレンスで仕様を調べる](https://dev-kossy.github.io/open-knowledge-format-ja/reference.html)
- [GitHubで原稿を読む](lessons/01.md) · [Pythonの実装例](scripts/demo.py) · [総合演習](lessons/15.md)

## 第2部以降で使う演習データ

「同じ売上という言葉でも、返金を差し引くかによって答えが変わる」という問題を題材に、指標の意味、根拠、実行するSQLを別々に記述してリンクします。[青葉書店のサンプル](examples/aoba/index.md)はその完成例です。データ、人物、確認履歴はすべて架空です。

Python 3.10以上で試せます。計算の実習には外部APIや課金設定は不要です。

```bash
git clone https://github.com/dev-kossy/open-knowledge-format-ja.git
cd open-knowledge-format-ja
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python third_party/okf/validate.py examples/aoba --strict --now 2026-04-10T15:00:00Z
.venv/bin/python examples/aoba/tools/run.py 2026-04-10
```

演習日時を固定すると11ファイル、エラー・警告ともに0件です。計算結果は1,700円です。Windowsでは `.venv/bin/python` を `.venv\Scripts\python.exe` に置き換えます。

## 教材を編集する

本文は [lessons/](lessons/) のMarkdown、表示と動作は [web/](web/) にあります。原稿の更新後は、上記の仮想環境で次のコマンドを実行します。各章の「確認問題」以下の選択肢と解説からクイズが生成されます。

```bash
.venv/bin/python scripts/build.py
.venv/bin/python scripts/check.py
.venv/bin/python -m http.server 8000 --bind 127.0.0.1
```

[ローカルのトップページ](http://127.0.0.1:8000/)を確認し、生成されたHTMLと検索データも一緒にコミットします。GitHub Pagesの公開元は `gh-pages` のルートです。公開時は確認済みの `main` と同じコミットまで `gh-pages` を進めます。グラフは第4章の公式生成物を教材用に調整した静的なスナップショットです。サンプルが変わったらグラフも再確認します。

## 参照元とライセンス

[公式リポジトリ](https://github.com/open-knowledge-format/open-knowledge-format)の [dfef2d1](https://github.com/open-knowledge-format/open-knowledge-format/tree/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1) を参照しています。[検証ツール](third_party/okf/validate.py)は同版の `skills/okf-generate/scripts/validate.py` を変更せず収録しています。Copyright 2026 Google LLC. [Apache License 2.0](third_party/okf/LICENSE.md) が適用されます。

[グラフ](visualizer.html)は同じ版の公式ビューアの生成結果をもとに、日本語の操作項目、レイアウト、配色、内部リンク、依存ライブラリの参照を変更しています。上記のApache License 2.0が適用されます。表示には [Cytoscape.js 3.28.1](third_party/cytoscape/LICENSE) と [Marked 12.0.0](third_party/marked/LICENSE.md) を同梱しています。
