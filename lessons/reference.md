# リファレンス

## フィールド早見表

コンセプトの共通必須キーは `type` です。「条件付き」は、該当する種類や項目を使った場合に必要になるものです。ドットはYAMLの入れ子、`[]` はリスト内の1項目を表します。

| キー | 条件 | 意味と書き方 |
| --- | --- | --- |
| `type` | 必須 | 種類を示す短い文字列。未知の種類も受理する |
| `title` | 任意 | 表示名。省略時はファイル名から補える |
| `description` | 任意 | 目次や検索結果に使う短い説明 |
| `tags` | 任意 | 文字列のリスト。文字列1つをカンマで分割しない |
| `resource` | 任意 | 文書が説明する対象そのもののURIや内部パス |
| `x-<producer>-<name>` | 推奨形 | 独自キー。未知のキーは入れ子の中でも保持する |
| `sources[].resource` | 条件付き | 出典ごとに必要。URL、パス、または調査範囲の記述 |
| `sources[].id` | 任意 | 脚注と結ぶ安定した識別子。本文から引用する場合に推奨 |
| `sources[].title` | 任意 | 人が読む出典の名前 |
| `sources[].author` | 任意 | 出典を作成した個人、組織、ツール等 |
| `sources[].last_modified` | 任意 | 出典自体の最終変更日時 |
| `sources[].usage_count` | 任意 | 期間内の利用回数。異種の指標を単純に順位付けしない |
| `usage_window` | 任意 | 利用期間を `from` と `to` で記録。各出典で上書き可 |
| `generated.by` | 条件付き | 生成情報を記録する場合に必要な作成者 |
| `generated.at` | 任意 | 内容の意味が最後に変わった日時 |
| `verified[].by` | 条件付き | 各確認記録の確認者。個人による確認は `human:識別子` |
| `verified[].at` | 条件付き | 各確認記録の日時。作成・確認ともに時刻まで書くことを推奨 |
| `status` | 任意 | `draft`、`stable`（既定）、`deprecated`。未知の状態は現行扱いしない |
| `superseded_by` | 任意 | 廃止したときの後継コンセプトのパス1件 |
| `stale_after` | 任意 | この時刻以上で再確認が必要。日付だけならその日のUTC午前0時 |
| `runtime` | 条件付き | Attested Computation に必須。実行環境と引数の意味を定める |
| `parameters[].name` | 条件付き | 宣言した引数ごとに名前が必要 |
| `parameters[].type` | 条件付き | 宣言した引数ごとに型が必要 |
| `parameters[].required` | 任意 | その引数の指定を必須にするか。既定は `false` |
| `computation` | 任意 | 計算本体のパス。未指定なら本文の Computation 節の先頭のフェンス付きコード |
| `executor.resource` | 任意 | 実行手順またはコードへの参照 |
| `executor.receipt` | 任意 | 実行ごとに返す証跡のフィールド名一覧 |
| `attester.resource` | 任意 | 証跡を判定する決定的なコードへの参照 |
| `okf_version` | ルート目次 | 例は `"0.3"`。引用符で囲った文字列。宣言を推奨 |
| `license` | ルート目次 | バンドルのライセンスを示すSPDX式またはファイルへのパス |

ルートの `index.md` には `title`、`description`、拡張キーも書けます。これらは個別のコンセプトに継承されません。下位の目次とすべての `log.md` にフロントマターは付けません。

## 用語集

| 用語 | 意味 |
| --- | --- |
| Knowledge Bundle | 独立して配布できるディレクトリ一式 |
| Bundle root | バンドルの最上位。先頭が `/` の内部参照の起点 |
| Concept / Concept ID | 知識の単位と、相対パスから末尾の `.md` を除いたID |
| Frontmatter / Body | ファイル冒頭のYAMLメタデータと、その後のMarkdown本文 |
| Asset | 画像、CSV、コードなどバンドル内のMarkdown以外のファイル |
| Producer / Consumer | 知識を書き出す側と、読み取って利用する側 |
| Provenance | コンセプトの元になった資料や調査範囲 |
| Credibility signal | 出典の利用状況や更新日など、信頼性を判断する材料 |
| Actor | 作成者や確認者。例は `human:aoi`、`team:qa`、`process:ci`、`tool/1.0` |
| Trust tier | 最終変更と同時刻以降の有効な確認記録から導く信頼段階 |
| Freshness | 見直し期限に達しているかどうか |
| Attested Computation | ある値の承認済み計算方法を独立して記述する種類 |
| Executor / Receipt / Attester | 計算の実行手段、その証跡、証跡を検査するコード |

## 仕様を原文で確かめる

| 公式仕様 | 読むとわかること |
| --- | --- |
| [§1–3](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#L13-L119) | 目的、用語、対象ファイルの判定 |
| [§4](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#L120-L237) | YAML 1.2、Markdown、共通キー、拡張 |
| [§5](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#L238-L371) | 出典、日時、確認履歴、信頼、状態、鮮度 |
| [§6–9](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#L373-L502) | パス、グラフ、作成者の表記、目次と履歴 |
| [§10](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#L504-L648) | 計算方法、引数、実行と照合 |
| [§11–13](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#L650-L765) | 適合条件、バージョン、互換性 |
| [付録A・B](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#L767) | 損益計算書の例と過去の変更点 |

## バージョンと移行

- **v0.1 → v0.2**　古い `timestamp` や `# Citations` を見つけたら、[付録B](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#L929)と照らして日時の意味と出典を確認します。
- **v0.2 → v0.3**　先頭が `/` でないパス項目は記述元のディレクトリから解決します。0.2以前または版宣言なしで解決できなかった場合はルートからの再試行が許されます。信頼段階には最後の意味変更より前の確認を含めません。
- **1.0未満の更新**　マイナー版にも破壊的変更があり得ます。採用版と差分を確認し、リンク先と信頼段階を再テストしましょう。

## よくある質問

### すべてのMarkdownにフロントマターが必要ですか？

いいえ。種類を持たないMarkdownはコンセプトの対象外です。検査時に警告が出る場合があります。[適合条件の実習](06.md)で確認できます。

### 最新の確認が自動処理なら、人の確認は無効ですか？

意味の変更以降に個人の確認が1件でもあれば `human-reviewed` です。直近の1件だけで判断しません。[確認履歴の演習](08.md)を参照してください。

### 公式のエージェントやBigQueryの契約が必要ですか？

基本の読み書きと本教材のPython実習には不要です。上流のBigQueryから自動生成する例には別途設定と費用の確認が必要です。

### 計算の実行検証に成功すれば、定義は最新ですか？

別々に判断します。[第9章の実習](09.md)では指定の計算と表示値の一致を確認します。定義の見直し期限や、元データの妥当性も個別に調べます。

## サンプルコードと公式資料

- [コンセプトの走査と生成](../scripts/demo.py) · [SQLiteでの実行](../examples/aoba/tools/run.py) · [照合処理](../examples/aoba/tools/attest.py)
- [総合演習の解答](../examples/retry/index.md) · [公式の検証ツール](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/skills/okf-generate/scripts/validate.py)
- [参照版の公式仕様](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md) · [公式リポジトリの最新版](https://github.com/open-knowledge-format/open-knowledge-format)

このガイドは参照コミット `dfef2d1` の仕様に基づく非公式の日本語解説です。例題、設計例、確認問題は教材独自の内容です。
