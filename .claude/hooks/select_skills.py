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
    lines = ["[skill-selector] この入力に該当するスキルです。作業の前に必ず適用してください。"]
    for entry in selected:
        lines.append(f"- {entry['name']}(一致: {', '.join(entry['hits'])})")
        lines.append(f"  要点: {entry['guidance']}")
    lines.append("同名のスキルが Skill ツールで利用可能な場合は、要点だけで済ませず本体を呼び出してください。")
    return "\n".join(lines)


def main() -> None:
    prompt = json.load(sys.stdin)["prompt"]
    index = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    selected = select(prompt, index)
    if selected:
        print(render(selected))


if __name__ == "__main__":
    main()
