---
type: Metric
title: 日別純売上
description: その日の販売額の合計から当日の返金額を引いたもの。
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

[レジ記録](../tables/register.md)から対象日の取引を抽出し、販売額の合計から返金額の合計を引く。決済前に取り消した取引は含めない。販売日と返金日が異なる場合も、返金した日の売上から返金額を引く。[^rule]

取引がない日は0円とする。返金額が販売額を上回った日は、純売上がマイナスになる。

# 計算例

4月10日に販売した本の代金は1,200円と800円で、合計2,000円。決済前に取り消した500円は含めない。同じ日に300円を返金したので、純売上は2,000円から300円を引いた1,700円となる。

[集計用のSQLと実行条件](../computations/net-sales.md)を参照。

[^rule]: [営業日ごとの集計規則](../policies/sales.md)
