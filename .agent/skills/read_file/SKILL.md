---
name: read_file
description: 指定されたファイルの内容を表示するスキルです。
---

# Instructions

このスキルは、指定されたファイルの内容を表示するために使用します。

1.  **引数の確認:** 表示したいファイルのパスを確認してください。
2.  **スクリプトの実行:** `scripts/cat_file.py` を実行して、ファイルの内容を表示してください。
    - コマンド: `python3 .agent/skills/read_file/scripts/cat_file.py <file_path>`
    - 引数 `<file_path>` には、表示したいファイルへの絶対パスまたは相対パスを指定します。
    - 例: `python3 .agent/skills/read_file/scripts/cat_file.py .agent/skills/hello_world/scripts/hello.py`

3.  **出力の確認:** コマンドの出力として、ファイルの内容が標準出力に表示されます。

**注意:**
- ファイルが存在しない場合や読み取り権限がない場合は、エラーメッセージが表示されます。
- セキュリティ上の理由から、`.env` ファイルへのアクセスは制限されています。
