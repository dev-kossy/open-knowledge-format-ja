# リファレンス

## フィールド早見表

すべてのコンセプトに共通して必要な項目は `type` だけです。表の「条件付き」は、特定の種類や項目を使うときに必須となることを示します。

表では、項目の階層をドットで区切り、リスト内の要素を `[]` で表します。たとえば、`sources[].resource` は `sources` に列挙した各出典の `resource` を指します。

| キー | 条件 | 意味と書き方 |
| --- | --- | --- |
| `type` | 必須 | コンセプトの種類を表す短い文字列。読み手は未知の種類も受け入れる |
| `title` | 任意 | 表示名。省略時はファイル名をもとに表示名を付けてもよい |
| `description` | 任意 | 目次や検索結果に載せる短い説明 |
| `tags` | 任意 | タグのリスト。文字列が1つだけなら、カンマが含まれていても1件のタグとして扱う |
| `resource` | 任意 | 文書が説明する対象のURIまたはバンドル内のパス |
| `x-<producer>-<name>` | 任意 | 独自の項目を追加するときに推奨される命名規則。文書を更新する際は、入れ子になった項目も含め、未知のキーと値を残す |
| `sources[].resource` | 条件付き | 出典ごとに必須。資料のURL、バンドル内のパス、または調査範囲を記述する |
| `sources[].id` | 任意 | 出典を識別するためのID。本文で引用するときは脚注のラベルに同じIDを使う |
| `sources[].title` | 任意 | 読者に示す資料の名前 |
| `sources[].author` | 任意 | 資料を作成した人、組織、ツールなど |
| `sources[].last_modified` | 任意 | 出典となった資料の最終更新日時 |
| `sources[].usage_count` | 任意 | 集計期間内の利用回数。閲覧と自動実行など、性質の異なる利用回数を単純に比較しない |
| `usage_window` | 任意 | 利用回数の集計期間。開始日時を `from`、終了日時を `to` に指定する。出典ごとに異なる期間を指定してもよい |
| `generated.by` | 条件付き | `generated` を記録する場合に必須。コンセプトの作成者を示す |
| `generated.at` | 任意 | 文書の意味が変わるような修正を最後に行った日時 |
| `verified[].by` | 条件付き | 確認記録ごとに必須。担当者が確認した場合は `human:識別子` と書く |
| `verified[].at` | 条件付き | 確認記録ごとに必須。確認した日時。`generated.at` と比較するため、両方とも時刻まで書くことを推奨 |
| `status` | 任意 | `draft`（下書き）、`stable`（利用可能、既定値）、`deprecated`（廃止）。未知の値は現行のものとして扱わない |
| `superseded_by` | 任意 | 廃止したコンセプトの後継を示すパス。指定するパスは1件のみ |
| `stale_after` | 任意 | 見直し期限。指定した時刻に達したら再確認する。日付だけの場合はUTCでその日の午前0時を指す |
| `runtime` | 条件付き | `Attested Computation` に必須。計算に使う実行環境と、引数の解釈方法を定める |
| `parameters[].name` | 条件付き | 引数ごとに必須。引数の名前 |
| `parameters[].type` | 条件付き | 引数ごとに必須。引数の型 |
| `parameters[].required` | 任意 | 実行時にその引数の指定を必須にするかどうか。既定値は `false` |
| `computation` | 任意 | 計算式やSQLを収めたファイルのパス。省略時は本文の `Computation` 節で、最初のフェンス付きコードブロックを使う |
| `executor.resource` | 任意 | 計算の実行手順または実行用コードの参照先 |
| `executor.receipt` | 任意 | 実行のたびに証跡として返す項目の一覧。例はジョブID、実行したSQL、計算結果 |
| `attester.resource` | 任意 | 実行証跡を照合するプログラムの参照先。同じ入力に対して常に同じ判定を返す |
| `okf_version` | ルートの目次のみ | 適用するOKFのバージョン。`"0.3"` のように引用符で囲む。記載を推奨 |
| `license` | ルートの目次のみ | バンドルのライセンスを示すSPDX式またはライセンスファイルのパス |

ルートの `index.md` には、このほかに `title`、`description`、独自の拡張キーを指定してもかまいません。ここで指定した値はバンドル全体に適用され、個々のコンセプトには継承されません。サブディレクトリの `index.md` と、すべての `log.md` にはフロントマターを付けません。

## 用語集

| 用語 | 意味 |
| --- | --- |
| Knowledge Bundle（バンドル） | 文書や関連ファイルをディレクトリ単位で配布するためにまとめたもの |
| Bundle root（バンドルのルート） | バンドルの最上位ディレクトリ。先頭が `/` の内部パスはここからたどる |
| Concept（コンセプト） | 1つの文書にまとめた知識の単位 |
| Concept ID（コンセプトID） | ルートを起点とする文書の相対パスから拡張子 `.md` を取り除いたもの |
| Frontmatter（フロントマター） | ファイルの先頭にYAMLで記述するメタデータ |
| Body（本文） | フロントマターの後に続くMarkdownの文章や表、コードなど |
| Asset（アセット） | バンドル内の画像やCSV、コードなど、拡張子が `.md` 以外のファイル |
| Producer / Consumer | バンドルの作り手と読み手。どちらも人やプログラムが担う |
| Provenance（出典） | コンセプトのもとになった資料や調査範囲 |
| Credibility signal | 資料の利用状況や更新日時など、出典の信頼性を判断する手がかり |
| Actor | 作成や確認を行った人、組織、処理などを識別する文字列。例は `human:aoi`、`team:qa`、`process:ci`、`tool/1.0` |
| Trust tier（信頼段階） | 現在の内容を誰が確認したかに応じて、読み手が判定する信頼の度合い |
| Freshness（鮮度） | 文書の見直し期限を迎えているかどうか |
| Attested Computation | 承認済みの計算方法を記述するコンセプト |
| Executor | 計算を実行して証跡を返すコードや手順 |
| Receipt（実行証跡） | 計算を実行したときに残す記録。実行したSQLや計算結果など |
| Attester | 実行証跡を調べて、指定の方法で計算したか、表示する値が実行結果と一致するかを判定するプログラム |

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

### v0.1からv0.2へ

更新日時は `timestamp` から `generated.at` に変わりました。出典は本文の `# Citations` 節からフロントマターの `sources` に移りました。旧形式の読み方は[付録B](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#L929)を参照してください。

### v0.2からv0.3へ

移行時には、次の2点を確認します。

- **パスの起点**　先頭が `/` でない内部パスは、記述したファイルのあるディレクトリからたどります。v0.2以前のバンドルやバージョンの記載がないバンドルで、フロントマターに書かれたパスの参照先が見つからない場合は、バンドルのルートから探し直してもかまいません。
- **信頼段階**　最後に文書の意味が変わった時刻より前の確認記録は、判定に含めません。同じ文書でも、移行後に信頼段階が下がることがあります。

v1.0未満では、マイナーバージョンの更新でも互換性が失われる場合があります。移行の前に仕様の変更点を確認し、リンク先や信頼段階をテストしてください。

## よくある質問

### すべてのMarkdownファイルにフロントマターが必要ですか？

いいえ。フロントマターがない文書や `type` を指定していない文書は、コンセプトとして扱いません。[第6章の実習](06.md)では、このような文書が含まれているときに検証ツールが出す警告を確認します。

### 担当者の確認後に自動チェックが入ると、信頼段階は下がりますか？

下がりません。最後に内容を変更した時刻以降に、担当者が確認した記録が1件でもあれば `human-reviewed` です。[第8章](08.md)では、改訂と確認の順序を時系列で追います。

### 公式のエージェントやBigQueryの契約が必要ですか？

この教材のPython実習や、OKFの基本的な読み書きには不要です。公式リポジトリのエージェントを使ってBigQueryから文書を自動生成する場合は、認証や課金の設定と利用料金を事前に確認してください。

### 実行結果の照合に成功したら、計算の定義も最新だと判断してよいですか？

いいえ。[第9章の実習](09.md)で照合するのは、指定のSQLを実行したか、表示する金額が実行結果と一致するかの2点です。定義の見直し期限や元データの妥当性は、別途確認します。

## サンプルコードと公式資料

- [コンセプトの走査と生成](../scripts/demo.py) · [SQLiteでの実行](../examples/aoba/tools/run.py) · [照合処理](../examples/aoba/tools/attest.py)
- [総合演習の解答](../examples/retry/index.md) · [公式の検証ツール](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/skills/okf-generate/scripts/validate.py)
- [参照版の公式仕様](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md) · [公式リポジトリの最新版](https://github.com/open-knowledge-format/open-knowledge-format)

このガイドは、公式リポジトリのコミット `dfef2d1` に収録された仕様をもとにした非公式の日本語解説です。例題、設計例、確認問題は教材用に作成しました。
