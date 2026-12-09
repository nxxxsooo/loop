#!/usr/bin/env python3
"""Validate the loop package, contracts, generated snippets, and provenance."""

from __future__ import annotations

import hashlib
import json
import re
import runpy
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
LOOP = SKILLS / "loop"
REFERENCES = LOOP / "references"
EXPECTED = {"loop"}
MODES = {"deep-grill", "deep-design", "deep-build", "impeccable"}
GSAP_REFERENCES = {
    "gsap-core",
    "gsap-frameworks",
    "gsap-performance",
    "gsap-plugins",
    "gsap-react",
    "gsap-scrolltrigger",
    "gsap-timeline",
    "gsap-utils",
}
EXPECTED_IMPLICIT_INVOCATION = {
    LOOP / "agents/openai.yaml": True,
    REFERENCES / "deep-grill/agents/openai.yaml": True,  # Standalone distribution.
}
EXPECTED_RAYCAST_SNIPPETS = {
    "loop": ";lp",
    "deep grill": ";dg",
    "deep design": ";dd",
    "deep build": ";db",
    "loop reorient": ";wt",
}
BUNDLE_REFRESH = "npx skills@latest add nxxxsooo/loop -g -y"
BUNDLED_UPSTREAMS = (
    "greensock/gsap-skills",
    "pbakaus/impeccable",
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frontmatter_name(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"{path}: missing frontmatter")
    try:
        closing = lines.index("---", 1)
    except ValueError as error:
        raise ValueError(f"{path}: missing closing frontmatter delimiter") from error
    for line in lines[1:closing]:
        if line.startswith("name:"):
            return line.split(":", 1)[1].strip()
    raise ValueError(f"{path}: missing name")


def entry_path(name: str) -> Path:
    return LOOP / "SKILL.md" if name == "loop" else REFERENCES / name / f"{name}.md"


def require_fragments(path: Path, fragments: tuple[str, ...], failures: list[str]) -> None:
    if not path.is_file():
        failures.append(f"{path}: missing contract file")
        return
    text = path.read_text(encoding="utf-8")
    for fragment in fragments:
        if fragment not in text:
            failures.append(f"{path}: missing contract fragment {fragment!r}")


def reject_fragments(path: Path, fragments: tuple[str, ...], failures: list[str]) -> None:
    if not path.is_file():
        failures.append(f"{path}: missing contract file")
        return
    text = path.read_text(encoding="utf-8")
    for fragment in fragments:
        if fragment in text:
            failures.append(f"{path}: contains retired contract fragment {fragment!r}")


def check_pinned_sources(root: Path, failures: list[str]) -> None:
    sources = json.loads((root / "bundle-sources.json").read_text(encoding="utf-8"))
    expected = {"impeccable"} | GSAP_REFERENCES
    if set(sources) != expected:
        failures.append(f"bundle-sources.json: expected {sorted(expected)}, got {sorted(sources)}")

    for name, source in sources.items():
        commit = source.get("commit", "")
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            failures.append(f"bundle-sources.json: {name} is not pinned to a commit")
        if name in GSAP_REFERENCES:
            local = (REFERENCES / "deep-design").relative_to(ROOT).as_posix()
            files = {f"references/{name}.md", f"assets/{name}.LICENSE"}
            if (
                source.get("source") != "https://github.com/greensock/gsap-skills"
                or source.get("path") != f"skills/{name}"
                or set(source["files"]) != files
            ):
                failures.append(f"bundle-sources.json: {name} must pin its relocated reference and license")
        elif name == "impeccable":
            local = (REFERENCES / name).relative_to(ROOT).as_posix()
            actual = {
                path.relative_to(root / local).as_posix()
                for path in (root / local).rglob("*") if path.is_file()
            }
            if source.get("path") != ".claude/skills/impeccable" or set(source["files"]) != actual:
                failures.append("bundle-sources.json: impeccable must pin its full relocated inventory")
        else:
            continue
        if source.get("local") != local:
            failures.append(f"bundle-sources.json: {name} must point to {local}")
        for relative, expected_hash in source["files"].items():
            path = root / local / relative
            if not path.is_file():
                failures.append(f"{path}: missing pinned source file")
            elif digest(path) != expected_hash:
                failures.append(f"{path}: differs from pinned source {commit}")


def main() -> int:
    failures: list[str] = []
    actual = {path.name for path in SKILLS.iterdir() if path.is_dir()}
    if actual != EXPECTED:
        failures.append(f"skill directories differ: expected {sorted(EXPECTED)}, got {sorted(actual)}")

    modes = {path.name for path in REFERENCES.iterdir() if path.is_dir()}
    if modes != MODES:
        failures.append(f"bundled mode directories differ: expected {sorted(MODES)}, got {sorted(modes)}")

    for name in sorted(EXPECTED | MODES):
        skill = entry_path(name)
        if not skill.is_file():
            failures.append(f"{skill}: missing")
            continue
        try:
            declared = frontmatter_name(skill)
        except ValueError as error:
            failures.append(str(error))
        else:
            if declared != name:
                failures.append(f"{skill}: name {declared!r} does not match directory {name!r}")

    check_pinned_sources(ROOT, failures)
    discoverable = {path.relative_to(ROOT).as_posix() for path in SKILLS.rglob("SKILL.md")}
    if (ROOT / ".git").exists():
        # Also catch entrypoints elsewhere in the package; omit ignored local tooling.
        files = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT
        )
        discoverable.update(path.decode() for path in files.split(b"\0") if path.split(b"/")[-1] == b"SKILL.md")
    expected_entries = {"skills/loop/SKILL.md"}
    if discoverable != expected_entries:
        failures.append(f"unexpected bundle entrypoints: {sorted(discoverable ^ expected_entries)}")

    contracts = {
        "loop": (
            "A fresh build loop starts when the user invokes `loop` for product progression",
            "## Select The Mode",
            "## Single-Stage Mode",
            "Start no persistent build loop and set no native goal for single-stage work.",
            *(f"references/{name}/{name}.md" for name in sorted(MODES)),
            "## Build Mode",
            "references/reorientation.md",
            "## Set The Native Goal",
            'opencode api post "/api/session/$OPENCODE_SESSION_ID/command"',
            '"name":"goal"',
            "Check status first",
            "Pause the goal before a reorientation explanation",
            "Clear the goal when the user stops, changes tasks, or changes the endpoint",
            "Single-stage requests and small fixes stay with the matching child or ordinary work.",
            "without asking the user to nominate a skill or choose a route",
            "Route By Artifact Readiness",
            "Preserve One Source Of State",
            "The user does not manage internal routing",
        ),
        "deep-grill": (
            "discovery mode",
            "audit mode",
            "Ask each round through the client's native question tool, including as many frontier decisions as it supports.",
            "When no question tool is available in the current mode, or the user prefers prose",
            "ask the same choices immediately as concise localized numbered prose and continue from the ordinary reply",
            "never ask the user to switch modes just to answer",
            "with the recommended option first and marked",
            "Do not repeat a native question in Markdown.",
            "confirmed Product Brief",
        ),
        "deep-design": (
            "confirmed Product Brief",
            "confirmed Build Contract",
            "../impeccable/impeccable.md",
            "Deep-design owns the design process, approvals, and Build Contract",
            "Planning authority does not authorize production UI edits",
            "Use OpenSpec As An Adapter",
            "Ask through the client's native question tool; when none is available in the current mode, or the user prefers prose",
            "ask the same concise localized question in prose and continue from the ordinary reply, keeping the pending decision and recommendation",
            "Never ask the user to switch modes just to answer, and do not repeat a native question in Markdown.",
            "These rules also govern reference, preview, and contract approval.",
            "If a relevant OpenSpec change is already active, continue its official workflow and treat its artifacts as the sole physical Build Contract. Do not open a second plan.",
            "If no relevant change is active, do not create one merely because OpenSpec is installed or initialized.",
            "Do not implement",
            "## UI Design Branch",
            "ui-research",
            "### On-demand component and motion guidance",
            "references/react-bits.md",
            "references/shadcn.md",
            "references/component-motion-provenance.md",
            *(f"references/{name}.md" for name in sorted(GSAP_REFERENCES)),
            "references/ui-design-workflow.md",
            "references/visual-evidence.md",
            "Backend-only work skips it",
        ),
        "deep-build": (
            "confirmed Build Contract",
            "Build In Verified Slices",
            "a delegate's report is not evidence",
            "Choose the subagent and model tier by the client's or user's own routing rules.",
            "Ask through the client's native question tool, or in concise prose when none is available or the user prefers it.",
            "When an active relevant OpenSpec change exists, it remains the sole task state.",
            "Focused TDD, debugging, review, or verification methods may support a slice, but they must not create a duplicate plan or replace OpenSpec task state.",
            "Changes:",
            "Remaining risks:",
            "## Execute UI Contracts",
            "../deep-design/references/react-bits.md",
            "../deep-design/deep-design.md#on-demand-component-and-motion-guidance",
            "../deep-design/references/shadcn.md",
            "actual implementation screenshots",
            "before migrating remaining pages",
        ),
    }
    require_fragments(
        SKILLS / "loop" / "references/reorientation.md",
        (
            "Treat only an entire trimmed `?` message, an explicit `$what` or `@what` invocation",
            "Do not intercept an ordinary question that merely contains `?`.",
            "Explain each quoted passage before anything else",
            "After explaining annotated `what?` passages, stop there instead",
            "State the last confirmed point, current workflow and step, changed artifacts, why the state matters, and the pending next action.",
            "Ask through the client's native question tool with `Continue` (recommended), `Adjust next action`, and `Stop`",
            "when none is available, give the same localized choices in concise prose without requesting a mode switch.",
            "End every active-work explanation with that continuation prompt.",
            "Execute the pending action only after the user chooses `Continue`.",
            "no resumable frontier exists",
            "what task to orient around",
        ),
        failures,
    )
    for name, fragments in contracts.items():
        require_fragments(entry_path(name), fragments, failures)
    for metadata, allowed in EXPECTED_IMPLICIT_INVOCATION.items():
        require_fragments(
            metadata,
            (f"allow_implicit_invocation: {str(allowed).lower()}",),
            failures,
        )

    # Packaged methods must survive installation and work without the retired skill.
    for name in sorted(EXPECTED | MODES):
        entry = entry_path(name)
        if not entry.is_file():
            continue
        description = next(
            (line for line in entry.read_text().splitlines() if line.startswith("description:")),
            "",
        )
        if description.split(":", 1)[-1].strip() in ("", ">", ">-", "|", "|-"):
            failures.append(f"{entry}: description must be a portable single-line scalar")
        if len(description.removeprefix("description:").strip().strip("'\"")) > 1024:
            failures.append(f"{entry}: description exceeds 1024 characters")
    for page in LOOP.rglob("*.md"):
        text = re.sub(r"^[ \t]*(`{3,}|~{3,})[^\n]*\n.*?^[ \t]*\1[ \t]*$", "", page.read_text(), flags=re.M | re.S)
        text = re.sub(r"`[^`\n]+`", "", text)
        for target in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", text):
            if "://" not in target and not target.startswith(("#", "mailto:")):
                if not (page.parent / target.split("#", 1)[0]).is_file():
                    failures.append(f"{page}: broken packaged reference {target}")
    require_fragments(
        REFERENCES / "deep-design/references/ui-design-workflow.md",
        ("No animation is also a valid decision", "There is no source quota", "Build Contract"),
        failures,
    )
    require_fragments(
        REFERENCES / "deep-design/references/visual-evidence.md",
        ("export", "actual", "Revision requests do not"),
        failures,
    )

    for readme_name in ("README.md", "README.en.md"):
        require_fragments(
            ROOT / readme_name,
            (BUNDLE_REFRESH, *BUNDLED_UPSTREAMS, "https://github.com/nxxxsooo/deep-grill", "docs/standalone-deep-grill.md"),
            failures,
        )

    reject_fragments(
        SKILLS / "loop" / "SKILL.md",
        (
            "Handle `?` Without Breaking Flow",
            "When the user's entire trimmed message is exactly `?`",
            "`request_user_input` is callable in the active mode",
            "OMO",
            "countdown or autoresume",
            "`grill-loop`",
            "Use `grilling`",
            "Offer `wayfinder`",
            "Wayfinder",
            "Wait for the next user reply",
            "not a skill",
        ),
        failures,
    )
    require_fragments(
        SKILLS / "loop" / "agents" / "openai.yaml",
        ("reorientation mode", "continuation choice"),
        failures,
    )

    for readme_name in ("README.md", "README.en.md"):
        reject_fragments(
            ROOT / readme_name,
            ("OMO", "countdown or autoresume", "倒计时或自动续接"),
            failures,
        )
    reject_fragments(
        entry_path("deep-grill"),
        (
            "recommend `grilling`",
            "hands that interview back to `grilling`",
            "mode-gated",
            "Ask the user to switch",
            "switch to Plan mode",
            "wait with the pending frontier intact",
            "grilling-upstream.md",
            "another grilling skill",
        ),
        failures,
    )
    reject_fragments(
        entry_path("deep-design"),
        (
            "mode-gated",
            "Ask the user to switch",
            "switch to Plan mode",
            "wait with the pending frontier intact",
            "Use concise prose only when the active client has no native question interface or the user explicitly chooses prose.",
            "design-taste-frontend",
            "improvement-only",
        ),
        failures,
    )
    license_path = LOOP / "LICENSE"
    if not license_path.is_file() or digest(license_path) != digest(ROOT / "LICENSE"):
        failures.append(f"{license_path}: missing or differs from repository LICENSE")

    raycast_path = LOOP / "assets/raycast-snippets.json"
    sync = runpy.run_path(str(ROOT / "scripts/sync-skill-artifacts.py"))
    if not raycast_path.is_file():
        failures.append(f"{raycast_path}: missing")
    else:
        try:
            snippets = json.loads(raycast_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as error:
            failures.append(f"{raycast_path}: invalid JSON: {error}")
        else:
            names = [item.get("name") for item in snippets if isinstance(item, dict)]
            expected_names = list(EXPECTED_RAYCAST_SNIPPETS)
            if names != expected_names:
                failures.append(
                    f"{raycast_path}: expected exactly ordered entries {expected_names}, "
                    f"got {names}"
                )
            else:
                for item in snippets:
                    if not isinstance(item, dict):
                        failures.append(f"{raycast_path}: every snippet must be an object")
                        continue
                    name = item.get("name")
                    expected = EXPECTED_RAYCAST_SNIPPETS.get(name)
                    if expected is None:
                        continue
                    if item.get("keyword") != expected:
                        failures.append(
                            f"{raycast_path}: {name!r} keyword must be {expected!r}"
                        )
                    try:
                        expected_text = sync["snippet_text"](name)
                    except (OSError, ValueError) as error:
                        failures.append(str(error))
                    else:
                        if item.get("text") != expected_text:
                            failures.append(
                                f"{raycast_path}: {name!r} text differs from "
                                "its canonical source"
                            )

    # DG is owned source, with an independently exportable package, not a vendor pin.
    try:
        exporter = runpy.run_path(str(ROOT / "scripts/export-deep-grill.py"))
        exporter["package"](ROOT)
    except (ValueError, OSError, KeyError) as error:
        failures.append(f"standalone DG manifest: {error}")
    check = subprocess.run(
        [sys.executable, str(REFERENCES / "deep-grill/scripts/check-readme-sync.py"), "--entry", "deep-grill.md"],
        capture_output=True, text=True,
    )
    if check.returncode:
        failures.append(check.stderr or check.stdout)
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1

    print("loop bundle contracts, snippets, licenses, and pinned sources are valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
