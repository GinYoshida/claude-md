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

### CLAUDE.md の全会話への適用

`CLAUDE.md` は、本リポジトリを接続しない会話には届かない。
そのため、同じセットアップスクリプトで `~/.claude/CLAUDE.md` にも配置する。

```bash
cp /opt/claude-md/CLAUDE.md ~/.claude/CLAUDE.md
```

- 対象は、このスクリプトを設定したクラウド環境で新しく始めた会話のみ。
- 本リポジトリを接続した会話では同じ内容が 2 回読み込まれるが、矛盾は生じない。
- 変更は `main` へのマージ後に反映される。スクリプトの結果が再利用される場合があり、次の会話ですぐ反映されるとは限らない。

### スキル本体の導入

台帳のスキルを Skill ツールから呼び出すには、プラグインとして導入する必要がある。
リポジトリを会話へ接続するだけでは、Skill ツールの一覧に載らない。
そのため、同じセットアップスクリプトで、上記の設定の配置より後に次を実行する(導入時に `~/.claude/settings.json` へ追記されるため)。

```bash
claude plugin marketplace add GinYoshida/superpowers
claude plugin marketplace add NVIDIA/nvidia-kaggle
claude plugin install superpowers@superpowers-dev
claude plugin install data@anthropic-plugin-directory
claude plugin install nvidia-kaggle@nvidia-kaggle
claude plugin install huggingface-skills@anthropic-plugin-directory
```

| プラグイン | 発行元 | 用途 |
|---|---|---|
| `superpowers` | obra (フォークを使用) | 設計・計画・デバッグなどの進め方 |
| `data` | Anthropic | データの概観、統計分析、可視化、分析結果の検算 |
| `nvidia-kaggle` | NVIDIA | Kaggle の議論・公開ノートブック・解法の調査 |
| `huggingface-skills` | Hugging Face | 文献検索、データセット参照、モデル学習 |

文献検索には、クラウド環境のネットワーク設定で `huggingface.co` を許可する必要がある。

導入の確認は、新しい会話で `claude plugin list` を実行し、上記の 4 件が `enabled` であることを見る。
