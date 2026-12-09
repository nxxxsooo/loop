#!/usr/bin/env python3
"""Check or regenerate README excerpts and Raycast text from canonical skills."""

import argparse
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
LOOP = ROOT / "skills/loop"
GRILL = LOOP / "references/deep-grill"
ENTRIES = {"loop": LOOP / "SKILL.md", "deep-grill": GRILL / "deep-grill.md"}
SNIPPETS = {
    "loop": None,
    "deep grill": "deep-grill",
    "deep design": "deep-design",
    "deep build": "deep-build",
    "loop reorient": None,
}


def body(name: str) -> str:
    text = ENTRIES[name].read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) != 3 or parts[0]:
        raise ValueError(f"{name}: invalid frontmatter")
    return parts[2].strip()


def snippet_text(name: str) -> str:
    if name == "loop":
        return body(name)
    mode = SNIPPETS[name]
    if mode is not None:
        return f"Use loop's {mode} mode for this request. Read references/{mode}/{mode}.md from the Loop skill and follow it through its single-stage endpoint."
    # Accepted standalone prompt, hand-written from loop's reorientation protocol.
    return (ROOT / "scripts/loop-reorient.txt").read_text(encoding="utf-8").strip()


def outputs() -> dict[Path, str]:
    result = {}
    for name, pages in {
        "loop": (ROOT / "README.md", ROOT / "README.en.md"),
        "deep-grill": (GRILL / "README.md", GRILL / "README.zh-CN.md"),
    }.items():
        start, end = (f"<!-- {name}-skill-body:{suffix} -->" for suffix in ("start", "end"))
        excerpt = "\n".join("> " + line if line else ">" for line in body(name).splitlines())
        for path in pages:
            text = path.read_text(encoding="utf-8")
            if text.count(start) != 1 or text.count(end) != 1:
                raise ValueError(f"{path}: expected one excerpt marker pair")
            pattern = re.escape(start) + r"\n.*?\n" + re.escape(end)
            rendered, count = re.subn(pattern, lambda _: f"{start}\n{excerpt}\n{end}", text, flags=re.DOTALL)
            if count != 1:
                raise ValueError(f"{path}: invalid excerpt markers")
            result[path] = rendered
    path = LOOP / "assets/raycast-snippets.json"
    snippets = json.loads(path.read_text(encoding="utf-8"))
    if [item["name"] for item in snippets] != list(SNIPPETS):
        raise ValueError("unexpected Raycast snippet names or order")
    for item in snippets:
        item["text"] = snippet_text(item["name"])
    result[path] = json.dumps(snippets, ensure_ascii=False, indent=2) + "\n"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="check generated text without writing (default)")
    mode.add_argument("--write", action="store_true", help="update generated text")
    args = parser.parse_args()
    try:
        rendered = outputs()
    except (ValueError, OSError, KeyError) as error:
        print(error, file=sys.stderr)
        return 1
    changed = [path for path, text in rendered.items() if path.read_text(encoding="utf-8") != text]
    if args.write:
        for path in changed:
            path.write_text(rendered[path], encoding="utf-8")
    for path in changed:
        print(f"{'updated' if args.write else 'stale'}: {path.relative_to(ROOT)}")
    return 0 if args.write or not changed else 1


if __name__ == "__main__":
    raise SystemExit(main())
