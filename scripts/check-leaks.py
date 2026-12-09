#!/usr/bin/env python3
"""Check tracked text files for personal context before a release."""

import argparse
import ipaddress
import json
import os
from pathlib import Path
import re
import subprocess
import sys


PATH_RULES = {
    "absolute-home-path": re.compile(r"/(?:Users|home)/[^/\s<>]+/|(?i:[a-z]:\\users\\)"),
    "documents-home-path": re.compile(r"[~]/Documents/"),
}
IPV4 = re.compile(r"(?<![\w.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?!\w|\.[0-9])")
PRIVATE_PREFIX = re.compile(r"^(?:10\.|172\.(?:1[6-9]|2[0-9]|3[01])\.|192\.168\.)")
EMAIL = re.compile(r"(?<![\w@])[\w.%+-]+@(?:[a-z0-9-]+\.)+[a-z]{2,}(?![\w-])", re.IGNORECASE)
ALLOWED_EMAILS = {
    "export@example.invalid",  # Git identity for the isolated export test.
    "git@github.com",  # GitHub SSH username and host in the exporter.
    "you@company.com",  # Form placeholder in the design reference.
}
UPSTREAM_RECORDS = "skills/loop/references/deep-design/assets/component-motion-installation-records.json"


def token_rules(root, tracked, tokens_path):
    resolved = tokens_path.resolve()
    for path in (tokens_path.absolute(), resolved):
        if path.is_relative_to(root) and path.relative_to(root).as_posix() in tracked:
            raise ValueError("the personal token file must be untracked")
    try:
        text = resolved.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("No personal token file; running generic leak checks only.")
        return {}

    rules = {}
    for number, line in enumerate(text.splitlines(), 1):
        token = line.strip()
        if not token or token.startswith("#"):
            continue
        pattern = token.removeprefix("regex:") if token.startswith("regex:") else re.escape(token)
        try:
            rules[f"personal-token (line {number})"] = re.compile(pattern)
        except re.error:
            raise ValueError(f"invalid personal-token regex at line {number}") from None
    return rules


def matched_rules(line, rules, allow_attribution):
    for name, pattern in rules.items():
        if pattern.search(line):
            yield name
    for match in IPV4.finditer(line):
        candidate = match.group()
        if not PRIVATE_PREFIX.match(candidate):
            continue
        try:
            ipaddress.IPv4Address(candidate)
        except ipaddress.AddressValueError:
            continue
        yield "private-ipv4"
        break
    if not allow_attribution and any(match.group().lower() not in ALLOWED_EMAILS for match in EMAIL.finditer(line)):
        yield "email-address"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tokens", type=Path, help="untracked token file (default: .local/leak-tokens.txt)")
    args = parser.parse_args()
    try:
        root = Path(os.fsdecode(subprocess.check_output(["git", "rev-parse", "--show-toplevel"]).rstrip(b"\n")))
        paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
        tracked = {os.fsdecode(path) for path in paths.split(b"\0") if path}
        sources = json.loads((root / "bundle-sources.json").read_text(encoding="utf-8"))
        excluded = {f"{source['local']}/{name}" for source in sources.values() for name in source["files"]}
        excluded.add(UPSTREAM_RECORDS)
        tokens = args.tokens.expanduser() if args.tokens else root / ".local/leak-tokens.txt"
        rules = {**PATH_RULES, **token_rules(root, tracked, tokens)}

        found = False
        for name in sorted(tracked - excluded):
            path = root / name
            data = os.fsencode(os.readlink(path)) if path.is_symlink() else path.read_bytes()
            if b"\0" in data:
                continue
            attribution = path.name.startswith("LICENSE") or path.name == "THIRD_PARTY_NOTICES.md"
            for number, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
                for rule in matched_rules(line, rules, attribution):
                    print(f"{name}:{number}: {rule}")
                    found = True
        return int(found)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Leak check failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
