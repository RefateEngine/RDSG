# Refate Datapack Style Guide (Beta)

> [!NOTE]
> この記事は作成段階であり、今後大幅に変更される可能性があります。
> 一部の古いRefateEngineライブラリはこのスタイルガイドを遵守していませんが、順次対応予定です

更新日:2026/12/7

- GitHub：[https://github.com/RefateEngine/RDSG](https://github.com/RefateEngine/RDSG)
- AIに読み込ませる場合は、次のURLを渡してください（本文のMarkdown）：[https://raw.githubusercontent.com/RefateEngine/RDSG/main/README.md](https://raw.githubusercontent.com/RefateEngine/RDSG/main/README.md)

## RDSGとは

マインクラフトデータパックには他のプログラミング言語と比較して、不足している機能が多く、大規模プロジェクトにおいて可読性や保守性を高く保つためにはユーザー自身が決まりを作ってコーディングする必要があります。

Refate Datapack Style Guideでは実際にRefateのプロジェクトで使用するルールをまとめており、ほかのデータパックプロジェクトにおいても参照していただけます。

## 目次

- [SC-Score](#sc-score)
- [NC-Naming Case](#nc-naming-case)

## SC-Score

データパック内で使用するscoreboardについて以下のように指定する

また、スコアホルダー名はRDSG内で変数または定数と呼称する

### SC-1

- グローバル変数・グローバル定数はすべて`#`から始める(ただし`#_`では始めない)
- ローカル変数・ローカル定数はすべて`#_`から始める

### SC-2

- スコアホルダー名の先頭には、その変数を使う処理がわかる接頭部を付ける
- 接頭部は `.` で区切り、任意の数だけ続けることができる
- 接頭部の中は snake_case を使用する
- 最後の `.` より後ろを変数名とする
- 接頭部が3つ以上等、長すぎると感じる場合、一部をオブジェクト名に移動することを検討する([SC-6](#sc-6))

### SC-3

- 変数名はすべてlowerCamelCase([NC-1](#nc-1-lowercamelcase))を使用する
- 定数名はすべてUPPER_SNAKE_CASE([NC-2](#nc-2-upper_snake_case))を使用する
- 数値の定数は値そのものを名前にしてよい

### SC-4

- ローカル変数、ローカル定数は原則resetしない
- ローカル変数、ローカル定数は以前の値が残っていることを前提に読まず、関数の冒頭で初期値の代入を行う
- resetはアンインストールなど一回きりの処理に限って行う
- 関数で使用するローカル変数、ローカル定数は、その関数の冒頭にコメントでまとめて列挙する

```mcfunction
# local: #_calc_avg.total #_calc_avg.INDEX_COUNT
scoreboard players set #_calc_avg.total tmp 0
scoreboard players set #_calc_avg.INDEX_COUNT tmp 4
```

> [!NOTE]
> ほかにスコアを持たないスコアホルダーをresetすると、スコアボードの表示状態に関係なく、全プレイヤーにパケットが送信されます。
> 一方、表示されていないオブジェクトへの値の代入ではパケットは送信されません。

### SC-5

- 小数を扱う変数・定数は、倍率を 10 の累乗で表し、変数名の直前の接頭部に `e<指数>` として付ける
  （例：`#math.e3.PI = 3142`）
- `e<指数>` は倍率を示すために予約し、ほかの目的の接頭部には使わない

```text
#global.difficulty
#math.1
#math.e3.PI
#_calc_avg.total
#_calc_avg.INDEX_COUNT
#_re_util.lib.inventory_sort.playerSlotNumber
```

### SC-6

- オブジェクト名は `<機能名>` の形にし、必要に応じて `.` で区切って続ける
- オブジェクト名の各部分は snake_case（[NC-3](#nc-3-snake_case)）を使用する
- `tmp` はローカル変数・ローカル定数専用とし、ほかの値を置かない
- `const` はグローバル定数専用とし、load時に値を代入したあとは書き換えない
- グローバル変数は、用途ごとのオブジェクトに置く
- [SC-2](#sc-2) に従って接頭部の一部を移した場合、移した部分をオブジェクト名に含める
- オブジェクトはすべてload時に作成する

### SC-7 ライブラリとして配布する場合

- スコアホルダー名の接頭部の先頭にライブラリ名を含める
- オブジェクト名の先頭にライブラリ名を含める（例：`re_util.tmp`、`re_util.const`）
- `tmp`・`const` もライブラリごとに用意し、ほかのデータパックと共有しない
- ほかのデータパックのオブジェクトやスコアホルダーを書き換えない
- reset はオブジェクトを指定して行う
- アンインストール用の関数を用意し、作成したオブジェクトをすべて削除する

## NC-Naming Case

変数などの命名規則について

### NC-1 lowerCamelCase

- lowerCamelCaseに含まれる数字は直前の単語に含め、次の単語は大文字から始める
- 数字から始まる名前は付けない
- 略語も1つの単語として扱う（例：`playerHp`、`uuidLow`）

### NC-2 UPPER_SNAKE_CASE

- すべて大文字で書き、単語は `_` で区切る
- 数字から始まる名前は付けない（数値の定数を除く、[SC-3](#sc-3)）
- 数字は直前の単語に含める（例：`VEC3_SCALE`）

### NC-3 snake_case

- すべて小文字で書き、単語は `_` で区切る
- 数字から始まる名前は付けない
- 数字は直前の単語に含める（例：`vec3_util`）
- `-` と `.` は使用しない
