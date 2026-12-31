---
type: Playbook
title: 現行の再試行手順
description: 冪等キーがある場合のみ同じキーで1回再試行する。
status: stable
sources:
  - id: contract
    resource: /source.txt
---

# 注文APIでタイムアウトした場合

v2で元の冪等キーがある場合は、同じキーを使って1回まで再試行する。
キーがない場合は自動再試行を止め、担当者が注文の成立状況を調べる。[^contract]

[^contract]: [注文APIの仕様](../source.txt)
