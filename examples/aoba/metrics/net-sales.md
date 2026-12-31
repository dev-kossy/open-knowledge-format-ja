---
type: Metric
title: 日別純売上
description: その日に成立した販売額から、同日の返金額を引いた金額。
tags: [売上, 日次]
sources:
  - id: rule
    resource: /policies/sales.md
    title: 営業日ごとの集計規則
    author: "team:accounting"
    last_modified: "2026-04-03"
generated: { by: "editor/1.0", at: "2026-04-03T03:00:00Z" }
verified:
  - { by: "human:aoi", at: "2026-04-01T02:00:00Z" }
  - { by: "process:daily", at: "2026-04-04T00:00:00Z" }
  - { by: "human:aoi", at: "2026-04-05T02:00:00Z" }
status: stable
stale_after: "2026-07-01"
x-aoba-unit: JPY
---

# 日別純売上

[レジ記録](../tables/register.md)を日本時間の営業日で絞り、販売額の合計から返金額の合計を引く。取消は集計しない。過去に売った本の返金も、返金した日に引く。[^rule]

単位は円。対象の記録がない日は0円とする。返金だけの日は負の値になり得る。

# 計算例

4月10日は、1,200円と800円の販売、500円の取消、300円の返金があった。純売上は 1,200 + 800 − 300 = 1,700 円となる。

[集計用のSQLと実行条件](../computations/net-sales.md)を参照。

[^rule]: [営業日ごとの集計規則](../policies/sales.md)
