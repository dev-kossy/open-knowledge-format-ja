---
type: Playbook
title: 現行の再試行手順
description: 最初の注文と同じ冪等キーを使う場合に限り、1回だけ再試行する。
status: stable
sources:
  - id: contract
    resource: /source.txt
---

# 注文APIでタイムアウトした場合

v2では、最初のリクエストで使った冪等キーが残っている場合に限り、同じキーで1回だけ再試行する。
元のキーがわからない場合は自動で再試行せず、担当者が注文の成立状況を調べる。[^contract]

[^contract]: [注文APIの仕様](../source.txt)
