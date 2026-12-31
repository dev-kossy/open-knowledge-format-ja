---
okf_version: "0.3"
title: 注文APIの再試行
description: 架空の注文APIがタイムアウトしたときに、再試行の条件を確認するための手順書。
---

# 障害対応

* [現行の再試行手順](playbooks/retry.md) - 最初の注文と同じ冪等キーを使う場合に限り、1回だけ再試行する。
* [旧版の再試行手順](playbooks/retry-v1.md) - 旧クライアントの挙動を再現する。
* [注文APIの仕様](source.txt) - 両方の手順書の根拠を確認する。
