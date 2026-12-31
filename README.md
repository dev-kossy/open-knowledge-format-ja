# OKF ガイド 日本語版

Open Knowledge Format（OKF）v0.3 をエンジニア・AI開発者向けに解説する非公式の学習教材です。[公式仕様](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md)をもとに、架空の青葉書店のレジを例に知識の記述と検証を学びます。

## 同じ日の売上が2,000円と1,700円になる理由

販売が1,200円と800円、決済前の取消が500円、前日に売れた本の返金が300円。売上を尋ねられたとき、販売の合計と返金後の純売上のどちらを答えるべきでしょうか。

OKFでは、こうした数字の意味や計算の根拠をMarkdownとYAMLで共有できます。次の例を順番に開いてみてください。

1. [目次](examples/aoba/index.md)から、知りたい指標を探す。
2. [日別純売上](examples/aoba/metrics/net-sales.md)から、[業務規則](examples/aoba/policies/sales.md)と[レジ記録の列](examples/aoba/tables/register.md)を確かめる。
3. [計算の定義](examples/aoba/computations/net-sales.md)から[実行するSQL](examples/aoba/tools/net-sales.sql)へ進み、返金額を引いているか確認する。

## 5分で試す

Python 3.10以上とGitを用意します。最初の計算は標準ライブラリだけで動きます。

```bash
git clone https://github.com/dev-kossy/open-knowledge-format-ja.git
cd open-knowledge-format-ja
python3 examples/aoba/tools/run.py 2026-04-10
```

1,700円と表示されます。続いて、集計方法と表示額をそれぞれ変えた場合に照合が失敗することを確認します。次の2つは意図的に終了コード1を返します。

```bash
python3 examples/aoba/tools/run.py 2026-04-10 --demo sql
python3 examples/aoba/tools/run.py 2026-04-10 --demo result
```

実習は承認済みSQLとプロセス内の記録を信頼する簡略版です。実在の店舗や人、実際の確認履歴を表すデータは含みません。

## 公式ツールでバンドルを検査する

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python third_party/okf/validate.py examples/aoba --strict --now 2026-04-10T15:00:00Z
```

演習日を固定すると11ファイル、エラー・警告ともに0件です。2026年7月1日以降の日付を使うと見直し時期を示す情報が1件出ます。

## 出典

[公式リポジトリ](https://github.com/open-knowledge-format/open-knowledge-format)の [dfef2d1](https://github.com/open-knowledge-format/open-knowledge-format/tree/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1) を参照しました。[検証ツール](third_party/okf/validate.py)は同版の `skills/okf-generate/scripts/validate.py` を変更せず収録しています。Copyright 2026 Google LLC. [Apache License 2.0](third_party/okf/LICENSE.md) が適用されます。
