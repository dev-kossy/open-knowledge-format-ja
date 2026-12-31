---
type: Playbook
title: 旧版の再試行手順
description: 旧クライアントの挙動を再現する。
status: deprecated
superseded_by: /playbooks/retry.md
sources:
  - id: contract
    resource: /source.txt
---

# v1の動作

タイムアウトした場合は、自動で再試行する。再試行は3回までとする。[^contract]
現在の手順は[改訂版](retry.md)を参照する。

[^contract]: [注文APIの仕様](../source.txt)
