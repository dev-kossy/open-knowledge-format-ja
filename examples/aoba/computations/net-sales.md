---
type: Attested Computation
title: 日別純売上の集計
description: 営業日を1日指定し、レジ記録から日別純売上を円で求める。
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

[レジ記録](../tables/register.md)に対して[集計SQL](../tools/net-sales.sql)を実行する。`day` は店舗の営業日で、形式は `YYYY-MM-DD`。結果は円単位の整数。

教材用の実行プログラムは、SQLiteの実行記録をメモリ内に保存する。照合プログラムは別に組み立てたSQLと、この実行記録を照合する。配布するバンドルには実行結果を保存しない。
