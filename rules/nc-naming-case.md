# NC-Naming Case

変数などの命名規則について

## NC-1 lowerCamelCase

- lowerCamelCaseに含まれる数字は直前の単語に含め、次の単語は大文字から始める
- 数字から始まる名前は付けない
- 略語も1つの単語として扱う（例：`playerHp`、`uuidLow`）

## NC-2 UPPER_SNAKE_CASE

- すべて大文字で書き、単語は `_` で区切る
- 数字から始まる名前は付けない（数値の定数を除く、[SC-3](sc-score.md#sc-3)）
- 数字は直前の単語に含める（例：`VEC3_SCALE`）

## NC-3 snake_case

- すべて小文字で書き、単語は `_` で区切る
- 数字から始まる名前は付けない
- 数字は直前の単語に含める（例：`vec3_util`）
- `-` と `.` は使用しない
