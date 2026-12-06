#!/usr/bin/env python3
"""Install and maintain selected cstack guidance and skills in a project."""

from __future__ import annotations

import argparse
import base64
import binascii
import hashlib
import json
import stat
import sys
import tempfile
from pathlib import Path
from typing import Any

STATE_DIR = ".cstack"
STATE_FILE = "manifest.json"
JOURNAL_FILE = "transaction.json"
MARKER = "cstack-managed"
AGENT_SKILL_DIRS = {"codex": ".agents/skills", "claude": ".claude/skills", "antigravity": ".agents/skills"}
SKILLS_DIR = Path("plugins/cstack/skills")
SKILL_RENAMES = {
    "babysit-pr": ("pull-request-workflow",),
    "debugging-and-change-impact": ("debugging",),
    "design-exploration": ("prototype-the-options",),
    "durable-learning": ("tribal-knowledge",),
    "engineering-design": ("design-the-architecture",),
    "file-pr": ("pull-request-workflow",),
    "formal-verification": ("prove-it-works",),
    "full-send": ("pull-request-workflow",),
    "full-stop": ("pull-request-workflow",),
    "measurement-and-benchmarks": ("performance-speed-up",),
    "modernize": ("resume-inherited-work",),
    "project-verification": ("user-journey-verification",),
    "takeover": ("resume-inherited-work",),
    "task-framing": ("grill-the-plan", "prepare-handoff"),
}


class CstackError(Exception):
    pass


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else (0o755 if data.startswith(b"#!") else 0o644)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temp_path = Path(handle.name)
        handle.write(data)
        handle.flush()
    try:
        temp_path.chmod(mode)
        temp_path.replace(path)
    finally:
        temp_path.unlink(missing_ok=True)


def source_root() -> Path:
    return Path(__file__).resolve().parent.parent


def parse_csv(values: list[str] | None) -> list[str]:
    return sorted({part.strip() for value in values or [] for part in value.split(",") if part.strip()})


def current_skill_names(skills: list[str]) -> list[str]:
    """Map renamed and consolidated skill selections to the current catalog."""
    return sorted({name for skill in skills for name in SKILL_RENAMES.get(skill, (skill,))})


def marker_block(text: str, name: str) -> str:
    start = f"<!-- {MARKER}:{name}:start -->"
    end = f"<!-- {MARKER}:{name}:end -->"
    if text.count(start) != text.count(end) or text.count(start) > 1:
        raise CstackError(f"found malformed cstack markers for {name}")
    if start not in text:
        return ""
    return text[text.index(start): text.index(end) + len(end)]


def guidance_layout(text: str) -> dict[str, str | int]:
    newline = "\r\n" if "\r\n" in text else "\n"
    prefix_newlines = 1 if not text or text.endswith(newline) else 2
    return {"newline": newline, "prefix_newlines": prefix_newlines}


def replace_block(text: str, name: str, block: str | None,
                  layout: dict[str, str | int] | None = None) -> str:
    start = f"<!-- {MARKER}:{name}:start -->"
    end = f"<!-- {MARKER}:{name}:end -->"
    newline = str((layout or guidance_layout(text))["newline"])
    current = marker_block(text, name)
    if current:
        before, remainder = text.split(current, 1)
        after = remainder
        if block:
            return before + block + after
        prefix_newlines = int((layout or guidance_layout(text))["prefix_newlines"])
        for _ in range(prefix_newlines):
            if before.endswith(newline):
                before = before[:-len(newline)]
        if after.startswith(newline):
            after = after[len(newline):]
        return before + after
    if not block:
        return text
    separator = "" if not text or text.endswith(("\n", "\r")) else newline
    return text + separator + newline + block + newline


def guidance_block(name: str, content: str, newline: str = "\n") -> str:
    content = content.replace("\r\n", "\n").replace("\r", "\n").rstrip().replace("\n", newline)
    return f"<!-- {MARKER}:{name}:start -->{newline}{content}{newline}<!-- {MARKER}:{name}:end -->"


def manifest_path(project: Path) -> Path:
    return project / STATE_DIR / STATE_FILE


def safe_target(project: Path, relative: str) -> Path:
    candidate = project / relative
    if candidate.is_symlink():
        raise CstackError(f"managed target is a symbolic link: {relative}")
    try:
        candidate.resolve().relative_to(project.resolve())
    except ValueError as exc:
        raise CstackError(f"managed path escapes the project: {relative}") from exc
    return candidate


def journal_path(project: Path) -> Path:
    return project / STATE_DIR / JOURNAL_FILE


def recover(project: Path) -> None:
    """Roll back an interrupted local write set before accepting another command."""
    path = journal_path(project)
    if not path.exists():
        return
    try:
        journal = json.loads(path.read_text(encoding="utf-8"))
        changes = journal["changes"]
    except (OSError, ValueError, KeyError, TypeError, binascii.Error) as exc:
        raise CstackError(f"cannot recover interrupted cstack update from {path}: {exc}") from exc
    for rel, change in reversed(list(changes.items())):
        target = safe_target(project, rel)
        current = target.read_bytes() if target.is_file() else None
        after = base64.b64decode(change["after"]) if change["after"] is not None else None
        before = base64.b64decode(change["before"]) if change["before"] is not None else None
        if current == after:
            if before is None:
                target.unlink(missing_ok=True)
            else:
                atomic_write(target, before)
        elif current != before:
            raise CstackError(f"interrupted update conflicts with later edits to {rel}; resolve it before continuing")
    path.unlink()


def load_manifest(project: Path) -> dict[str, Any]:
    path = manifest_path(project)
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise CstackError(f"no cstack installation found in {project}; run install first") from exc
    except (OSError, json.JSONDecodeError) as exc:
        raise CstackError(f"cannot read {path}: {exc}") from exc
    if value.get("version") != 1 or not isinstance(value.get("files"), dict):
        raise CstackError(f"unsupported or invalid manifest: {path}")
    return value


def checked_project(path: str) -> Path:
    project = Path(path).expanduser().resolve()
    if not project.is_dir():
        raise CstackError(f"project directory does not exist: {project}")
    return project


def validate_selection(root: Path, agent: str, skills: list[str]) -> None:
    available = {item.name for item in (root / SKILLS_DIR).iterdir() if item.is_dir() and (item / "SKILL.md").is_file()}
    unknown = sorted(set(skills) - available)
    if unknown:
        raise CstackError("unknown skill(s): " + ", ".join(unknown))
    if agent not in AGENT_SKILL_DIRS:
        raise CstackError(f"unsupported agent: {agent}")


def build_desired(root: Path, agent: str, skills: list[str], include_guidance: bool) -> dict[str, bytes]:
    result: dict[str, bytes] = {}
    if include_guidance:
        result["AGENTS.md"] = (root / "AGENTS.md").read_bytes()
    if include_guidance and agent == "claude":
        result["CLAUDE.md"] = b"@AGENTS.md\n"
    skill_base = AGENT_SKILL_DIRS[agent]
    for name in skills:
        source = root / SKILLS_DIR / name
        for item in sorted(source.rglob("*")):
            if item.is_file():
                relative = item.relative_to(source).as_posix()
                result[f"{skill_base}/{name}/{relative}"] = item.read_bytes()
    return result


def prepare(project: Path, root: Path, agent: str, skills: list[str], include_guidance: bool,
            old: dict[str, Any] | None) -> tuple[dict[str, str | None], dict[str, str], dict[str, Any]]:
    desired = build_desired(root, agent, skills, include_guidance)
    files: dict[str, str | None] = {}
    old_files = old["files"] if old else {}
    old_guidance = old.get("guidance", {}) if old else {}
    layouts = dict(old.get("guidance_layout", {})) if old else {}
    new_guidance = {"AGENTS.md": "agents"} if include_guidance else {}
    if include_guidance and agent == "claude":
        new_guidance["CLAUDE.md"] = "claude"

    # Preserve all project text around cstack's clearly marked guidance.
    for rel, name in new_guidance.items():
        destination = safe_target(project, rel)
        current = destination.read_bytes().decode("utf-8") if destination.exists() else ""
        existing = marker_block(current, name)
        previous_hash = old_guidance.get(rel)
        if existing and (not previous_hash or digest(existing.encode()) != previous_hash):
            raise CstackError(f"managed guidance was edited or is unowned: {rel}; resolve it before updating")
        content = desired.pop(rel).decode("utf-8")
        if rel not in layouts:
            layouts[rel] = guidance_layout(current)
        newline = str(layouts[rel]["newline"])
        new_block = guidance_block(name, content, newline)
        files[rel] = replace_block(current, name, new_block).encode("utf-8").hex()
        old_guidance.pop(rel, None)

    # Removed guidance is removed only if its exact managed block is unchanged.
    for rel in old_guidance:
        block_name = "agents" if rel == "AGENTS.md" else "claude"
        destination = safe_target(project, rel)
        current = destination.read_bytes().decode("utf-8") if destination.exists() else ""
        existing = marker_block(current, block_name)
        if not existing or digest(existing.encode()) != old["guidance"][rel]:
            raise CstackError(f"managed guidance was edited or is missing: {rel}; resolve it before updating")
        layout = layouts.pop(rel, guidance_layout(current))
        stripped = replace_block(current, block_name, None, layout)
        files[rel] = None if rel in old.get("created_guidance", []) and not stripped.strip() else stripped.encode("utf-8").hex()

    desired_hashes = {rel: digest(data) for rel, data in desired.items()}
    for rel, prior_hash in old_files.items():
        destination = safe_target(project, rel)
        if rel not in desired:
            if not destination.is_file() or digest(destination.read_bytes()) != prior_hash:
                raise CstackError(f"managed file was edited or is missing: {rel}; resolve it before updating")
            continue
        if destination.exists() and (not destination.is_file() or digest(destination.read_bytes()) != prior_hash):
            raise CstackError(f"managed file was edited or replaced: {rel}; resolve it before updating")
    for rel, data in desired.items():
        destination = project / rel
        if rel not in old_files and destination.exists():
            raise CstackError(f"destination already exists and is not managed by cstack: {rel}")
        files[rel] = data.hex()
    # Old managed files omitted from the desired selection are represented by an empty value.
    for rel in old_files:
        if rel not in desired:
            files[rel] = None
    return files, desired_hashes, layouts


def apply(project: Path, files: dict[str, str | None], manifest: dict[str, Any] | None) -> None:
    # Journal originals and intended bytes so a retry can roll back an interrupted write.
    mutations: dict[str, bytes | None] = {
        rel: bytes.fromhex(encoded) if encoded is not None else None for rel, encoded in files.items()
    }
    state_rel = f"{STATE_DIR}/{STATE_FILE}"
    mutations[state_rel] = (
        json.dumps(manifest, indent=2, sort_keys=True).encode() + b"\n" if manifest is not None else None
    )
    changes: dict[str, dict[str, str | None]] = {}
    for rel, after in mutations.items():
        target = safe_target(project, rel)
        before = target.read_bytes() if target.is_file() else None
        changes[rel] = {
            "before": base64.b64encode(before).decode() if before is not None else None,
            "after": base64.b64encode(after).decode() if after is not None else None,
        }
    atomic_write(journal_path(project), json.dumps({"changes": changes}, sort_keys=True).encode() + b"\n")
    for rel, after in mutations.items():
        target = safe_target(project, rel)
        if after is None:
            target.unlink(missing_ok=True)
        else:
            atomic_write(target, after)
    journal_path(project).unlink(missing_ok=True)
    if manifest is None:
        try:
            (project / STATE_DIR).rmdir()
        except OSError:
            pass


def command_install(args: argparse.Namespace) -> None:
    project = checked_project(args.project)
    recover(project)
    if manifest_path(project).exists():
        raise CstackError(f"cstack is already installed in {project}; run update instead")
    root = source_root()
    skills = current_skill_names(parse_csv(args.skills))
    validate_selection(root, args.agent, skills)
    include_guidance = args.guidance == "agents"
    files, hashes, layouts = prepare(project, root, args.agent, skills, include_guidance, None)
    guidance_hashes = {}
    created_guidance = [
        rel for rel in ("AGENTS.md", "CLAUDE.md")
        if rel in files and not safe_target(project, rel).exists()
    ]
    for rel, encoded in files.items():
        if rel in ("AGENTS.md", "CLAUDE.md") and encoded is not None:
            block_name = "agents" if rel == "AGENTS.md" else "claude"
            text = bytes.fromhex(encoded).decode()
            guidance_hashes[rel] = digest(marker_block(text, block_name).encode())
    manifest = {"version": 1, "agent": args.agent, "skills": skills, "include_guidance": include_guidance, "files": hashes,
                "guidance": guidance_hashes, "guidance_layout": layouts, "created_guidance": created_guidance}
    # Install all desired files. No existing destination can be clobbered due to preflight.
    apply(project, files, manifest)
    print(f"Installed cstack into {project} ({args.agent}; skills: {', '.join(skills) or 'none'}).")


def command_update(args: argparse.Namespace) -> None:
    project = checked_project(args.project)
    recover(project)
    old = load_manifest(project)
    root = source_root()
    agent = args.agent or old["agent"]
    skills = current_skill_names(parse_csv(args.skills) if args.skills is not None else old["skills"])
    include_guidance = args.guidance == "agents" if args.guidance else old.get("include_guidance", True)
    validate_selection(root, agent, skills)
    changes, hashes, layouts = prepare(project, root, agent, skills, include_guidance, old)
    guidance_hashes = {}
    for rel, encoded in changes.items():
        if rel in ("AGENTS.md", "CLAUDE.md") and encoded is not None:
            name = "agents" if rel == "AGENTS.md" else "claude"
            block = marker_block(bytes.fromhex(encoded).decode(), name)
            if block:
                guidance_hashes[rel] = digest(block.encode())
    # Guidance that was retained but unchanged also stays in the manifest.
    for rel, value in old.get("guidance", {}).items():
        if (rel not in guidance_hashes and rel in ("AGENTS.md", "CLAUDE.md") and include_guidance
                and ((rel == "AGENTS.md") or agent == "claude")):
            guidance_hashes[rel] = value
    created_guidance = list(old.get("created_guidance", []))
    for rel in ("AGENTS.md", "CLAUDE.md"):
        if rel in changes and rel in guidance_hashes and rel not in old.get("guidance", {}) and not safe_target(project, rel).exists():
            created_guidance.append(rel)
    for rel, encoded in changes.items():
        if rel in ("AGENTS.md", "CLAUDE.md") and encoded is None and rel in created_guidance:
            created_guidance.remove(rel)
    manifest = {"version": 1, "agent": agent, "skills": skills, "include_guidance": include_guidance, "files": hashes,
                "guidance": guidance_hashes, "guidance_layout": layouts, "created_guidance": created_guidance}
    apply(project, changes, manifest)
    print(f"Updated cstack in {project} ({agent}; skills: {', '.join(skills) or 'none'}).")


def command_remove(args: argparse.Namespace) -> None:
    project = checked_project(args.project)
    recover(project)
    old = load_manifest(project)
    changes: dict[str, str | None] = {}
    # Check every file and guidance block before removing anything.
    for rel, expected in old["files"].items():
        target = safe_target(project, rel)
        if not target.is_file() or digest(target.read_bytes()) != expected:
            raise CstackError(f"managed file was edited or is missing: {rel}; resolve it before removal")
        changes[rel] = None
    for rel, expected in old.get("guidance", {}).items():
        target = safe_target(project, rel)
        text = target.read_bytes().decode("utf-8") if target.exists() else ""
        name = "agents" if rel == "AGENTS.md" else "claude"
        block = marker_block(text, name)
        if not block or digest(block.encode()) != expected:
            raise CstackError(f"managed guidance was edited or is missing: {rel}; resolve it before removal")
        layout = old.get("guidance_layout", {}).get(rel, guidance_layout(text))
        stripped = replace_block(text, name, None, layout)
        changes[rel] = None if rel in old.get("created_guidance", []) and not stripped.strip() else stripped.encode().hex()
    apply(project, changes, None)
    print(f"Removed cstack-managed content from {project}.")


def command_list(_: argparse.Namespace) -> None:
    root = source_root()
    for item in sorted((root / SKILLS_DIR).iterdir()):
        skill_file = item / "SKILL.md"
        if item.is_dir() and skill_file.is_file():
            print(item.name)


def command_check(args: argparse.Namespace) -> None:
    """Check that an installed selection is intact and in its agent's skill directory."""
    project = checked_project(args.project)
    manifest = load_manifest(project)
    agent = manifest.get("agent")
    skills = manifest.get("skills")
    files = manifest.get("files")
    valid_agent = isinstance(agent, str) and agent in AGENT_SKILL_DIRS
    if not valid_agent or not isinstance(skills, list) or not isinstance(files, dict):
        raise CstackError("invalid installation manifest: expected a supported agent, skills, and files")

    skill_base = AGENT_SKILL_DIRS[agent]
    for skill in skills:
        if not isinstance(skill, str) or not skill:
            raise CstackError("invalid installation manifest: skill names must be non-empty strings")
        skill_file = f"{skill_base}/{skill}/SKILL.md"
        if skill_file not in files:
            raise CstackError(f"manifest does not install {skill_file}")

    for rel, expected in files.items():
        if not isinstance(rel, str) or not isinstance(expected, str):
            raise CstackError("invalid installation manifest: file paths and hashes must be strings")
        target = safe_target(project, rel)
        if not target.is_file():
            raise CstackError(f"managed file is missing: {rel}")
        if digest(target.read_bytes()) != expected:
            raise CstackError(f"managed file differs from the manifest: {rel}")

    guidance = manifest.get("guidance", {})
    if not isinstance(guidance, dict):
        raise CstackError("invalid installation manifest: guidance must be a mapping")
    for rel, expected in guidance.items():
        if not isinstance(rel, str) or not isinstance(expected, str):
            raise CstackError("invalid installation manifest: guidance paths and hashes must be strings")
        target = safe_target(project, rel)
        text = target.read_bytes().decode("utf-8") if target.is_file() else ""
        name = "agents" if rel == "AGENTS.md" else "claude"
        block = marker_block(text, name)
        if not block or digest(block.encode()) != expected:
            raise CstackError(f"managed guidance is missing or differs from the manifest: {rel}")

    print(f"Checked cstack in {project} ({agent}; skills: {', '.join(skills) or 'none'}).")


def parser() -> argparse.ArgumentParser:
    main = argparse.ArgumentParser(description="Install and maintain cstack guidance and skills in a project.")
    commands = main.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="list available cstack skills").set_defaults(run=command_list)
    check = commands.add_parser("check", help="check an installation against its manifest and agent skill directory")
    check.add_argument("project", help="target project directory")
    check.set_defaults(run=command_check)
    install = commands.add_parser("install", help="install selected guidance and skills")
    install.add_argument("project", help="target project directory")
    install.add_argument("--agent", choices=sorted(AGENT_SKILL_DIRS), default="codex")
    install.add_argument("--guidance", choices=("agents", "none"), default="agents", help="install shared guidance or skills only")
    install.add_argument("--skills", nargs="*", default=[], metavar="NAME", help="skill names (comma or space separated)")
    install.set_defaults(run=command_install)
    update = commands.add_parser("update", help="update the existing installation; optional selection changes")
    update.add_argument("project", help="target project directory")
    update.add_argument("--agent", choices=sorted(AGENT_SKILL_DIRS), help="change the target agent")
    update.add_argument("--guidance", choices=("agents", "none"), help="change whether shared guidance is installed")
    update.add_argument("--skills", nargs="*", metavar="NAME", help="replace the selected skill set")
    update.set_defaults(run=command_update)
    remove = commands.add_parser("remove", help="remove cstack-managed content from a project")
    remove.add_argument("project", help="target project directory")
    remove.set_defaults(run=command_remove)
    return main


def main() -> int:
    args = parser().parse_args()
    try:
        args.run(args)
    except (CstackError, OSError, UnicodeError) as exc:
        print(f"cstack: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
