---
type: Table
title: レジ記録
description: 販売、返金、取消の各処理を1行ずつ記録する。
resource: /data/register.csv
tags: [レジ, 日次]
---

# レジ記録

[サンプルCSV](../data/register.csv)は架空の店舗の記録。1行が1回の処理に対応する。同じ取引に対する後日の返金も独立した行になる。

# Schema

| 列名 | 内容 |
| --- | --- |
| `event_id` | 処理ごとの一意なID |
| `day` | 店舗の営業日。日本時間で `YYYY-MM-DD` |
| `kind` | `sale`、`refund`、`void` のいずれか |
| `amount_yen` | 税込の金額。返金も正の整数で記録する |

集計時の符号は[営業日ごとの集計規則](../policies/sales.md)で決まる。
