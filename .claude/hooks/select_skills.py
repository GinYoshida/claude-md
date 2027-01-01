#!/usr/bin/env python3
"""UserPromptSubmit hook: スキル台帳をキーワード検索し、該当スキルをコンテキストに注入する。

標準入力: Claude Code が渡すフック入力 JSON ("prompt" にユーザーの入力が入る)。
標準出力: ここに書いた文字列が、その入力に対するコンテキストとして追加される。
"""
import json
import sys
from pathlib import Path

INDEX_PATH = Path(__file__).resolve().parent.parent / "skills-index.json"
MAX_SKILLS = 3


def select(prompt: str, index: list[dict]) -> list[dict]:
    """プロンプトに含まれるキーワード数の多い順に、最大 MAX_SKILLS 件を返す。"""
    text = prompt.lower()
    scored = []
    for entry in index:
        hits = [kw for kw in entry["keywords"] if kw.lower() in text]
        if hits:
            scored.append((len(hits), entry, hits))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [{**entry, "hits": hits} for _, entry, hits in scored[:MAX_SKILLS]]


def render(selected: list[dict]) -> str:
    lines = ["[skill-selector] この入力に該当する可能性があるスキルの候補です。まだ呼び出さないでください。"]
    for entry in selected:
        lines.append(f"- {entry['name']}(一致: {', '.join(entry['hits'])})")
        lines.append(f"  要点: {entry['guidance']}")
    lines.append("入力の意図に合う候補があれば、作業の前に、使いたいスキル名と理由を 1 行ずつ示し、使ってよいかユーザーに確認してください。承認後に Skill ツールで本体を呼び出します。意図に合わない候補は、触れずに無視してください。")
    return "\n".join(lines)


def main() -> None:
    prompt = json.load(sys.stdin)["prompt"]
    index = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    selected = select(prompt, index)
    if selected:
        print(render(selected))


if __name__ == "__main__":
    main()
