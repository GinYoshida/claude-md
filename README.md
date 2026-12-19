# claude-md

Claude Code 用の個人設定 (CLAUDE.md) 置き場。

## スキル選択フック

ユーザーの入力ごとにスキル台帳をキーワード検索し、該当スキルをコンテキストへ注入する。

| ファイル | 役割 |
|---|---|
| `.claude/settings.json` | `UserPromptSubmit` フックの登録 |
| `.claude/hooks/select_skills.py` | 台帳を検索し、該当スキル(最大 3 件)を出力 |
| `.claude/skills-index.json` | スキル台帳(スキル名・キーワード・要点) |

スキルの追加は `skills-index.json` に 1 件追記する。動作確認は次のコマンドで行う。

```bash
echo '{"prompt":"バグの原因を調べて"}' | python3 .claude/hooks/select_skills.py
```

### 複数リポジトリの会話への適用

複数リポジトリを接続したクラウドの会話では、リポジトリ内の `.claude/settings.json` が読まれない。
そのため、クラウド環境のセットアップスクリプトで本リポジトリを `/opt/claude-md` に取得し、`user-settings.json` をユーザー単位の設定 (`~/.claude/settings.json`) として配置する。
