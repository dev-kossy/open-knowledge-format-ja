---
type: Table
title: レジ記録
description: 販売、返金、取り消しの各処理を1件につき1行ずつ記録する。
resource: /data/register.csv
tags: [レジ, 日次]
---

# レジ記録

[サンプルCSV](../data/register.csv)の1行は、レジでの1回の処理を表す。後日、代金を返金した場合は、販売時の行を残して新たに返金の行を追加する。

# Schema

| 列名 | 内容 |
| --- | --- |
| `event_id` | 処理ごとの一意なID |
| `day` | 処理を行った営業日。日本時間の日付を `YYYY-MM-DD` 形式で記録する |
| `kind` | `sale`、`refund`、`void` のいずれか |
| `amount_yen` | 税込の金額。返金も正の整数で記録する |

どの金額を足し、どの金額を引くかは[営業日ごとの集計規則](../policies/sales.md)で決まる。
