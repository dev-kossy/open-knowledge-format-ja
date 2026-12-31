---
type: Attested Computation
title: 日別純売上の集計
description: レジの記録をもとに、指定した日の純売上を計算する。
runtime: sqlite
parameters:
  - { name: day, type: date, required: true }
computation: /tools/net-sales.sql
executor:
  resource: /tools/run.py
  receipt: [job_id, executed_sql, result]
attester:
  resource: /tools/attest.py
sources:
  - { resource: /policies/sales.md }
---

# 日別純売上の集計

[集計SQL](../tools/net-sales.sql)の `day` に対象の営業日を `YYYY-MM-DD` 形式で指定する。SQLは[レジ記録](../tables/register.md)を集計し、純売上を円単位の整数で返す。

実行プログラムは、SQLiteで実行したSQLと集計結果をメモリに保存する。照合プログラムは、実際に使ったSQLが承認済みのSQLと一致するか、表示額が集計結果と一致するかを確かめる。実行時の記録は配布用のバンドルに含めない。
