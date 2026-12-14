#!/usr/bin/env python3
"""CDE distribution CLI. Only this trusted checkout supplies executable code."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tempfile
from datetime import date, datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
VERSION = r"(?:0|[1-9][0-9]{0,8})"
SEMVER = rf"{VERSION}\.{VERSION}\.{VERSION}"
CLIENTS = ("codex", "claude-code", "grok-build")
FOUNDING_SHA = "8fca1b857aa0fd348460034d6db5649fe473a835eeefc103824a18a6398d38a2"
EMPTY = b'{"status":"unreleased"}\n'
NOTICE = b"# CDE \xe2\x80\x94 no approved release available\n"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def key(version):
    require(isinstance(version, str) and re.fullmatch(SEMVER, version), "invalid stable version")
    return tuple(map(int, version.split(".")))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def requirements(data, version):
    key(version)
    lines = data.decode("utf-8").splitlines()
    headers = [line.strip() for line in lines if line.startswith("**Version:")]
    require(len(headers) == 1 and re.fullmatch(
        rf"\*\*Version:\*\* {re.escape(version)}(?: \([^()]+\))?", headers[0]),
        "version mismatch or missing header")
    status = [line.strip() for line in lines if line.startswith("**Status:")]
    require(len(status) == 1 and status[0] in {
        "**Status:** Approved", "**Status:** Approved standard", "**Status:** Proposed standard"
    }, "unrecognized or draft status")
    if version == "1.4.0":
        require(digest(data) == FOUNDING_SHA, "founding release changed")
    if status[0].endswith("Proposed standard"):
        require(digest(data) == FOUNDING_SHA, "unapproved proposed standard")
    require(not re.search(r"\b(draft|preview|unreleased|rc[0-9]*)\b",
                          " ".join(lines[:2] + headers), re.I), "draft header")
    ids = set()
    for line in lines:
        if not re.match(r"^- \*\*[A-Z][A-Z0-9]*[-–]", line):
            continue
        match = re.fullmatch(r"- \*\*([A-Z]+)-([0-9, –-]+):\*\* \S.*", line)
        require(match, "malformed requirement: " + line[:60])
        prefix, group = match.groups()
        for span in group.split(", "):
            require(re.fullmatch(r"[0-9]{2}(?:[–-][0-9]{2})?", span), "invalid ID range")
            numbers = re.split("[-–]", span)
            start, end = int(numbers[0]), int(numbers[-1])
            require(0 < start <= end, "invalid requirement bounds")
            for n in range(start, end + 1):
                name = f"{prefix}-{n:02}"
                require(name not in ids, "duplicate " + name)
                ids.add(name)
    require(ids, "missing requirement IDs")
    return sorted(ids)


def manifest(data, version, day, approver):
    require(isinstance(day, str) and date.fromisoformat(day).isoformat() == day
            and day <= datetime.now(timezone.utc).date().isoformat(), "invalid release date")
    require(isinstance(approver, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ._@-]{0,99}", approver),
            "invalid approver")
    return dict(version=version, release_date=day, sha256=digest(data),
                canonical_path="CDE.md", release_path=f"releases/{version}/CDE.md",
                status="approved", approved_by=approver,
                requirement_ids=requirements(data, version))


def check_pair(raw, data):
    m = json.loads(raw)
    expected = manifest(data, m["version"], m["release_date"], m["approved_by"])
    require(raw == encode(expected), "manifest, IDs or SHA-256 mismatch")
    return expected


def progression(old, new):
    if old:
        require(key(old["version"]) < key(new["version"]), "rollback or version reuse")
        require(old["release_date"] <= new["release_date"], "release date regression")
        missing = set(old["requirement_ids"]) - set(new["requirement_ids"])
        require(not missing, f"lost IDs: {sorted(missing)}")


def read(path):
    require(path.is_file() and not path.is_symlink(), f"missing or unsafe file {path}")
    return path.read_bytes()


def git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), *args], capture_output=True,
                          check=True, timeout=60, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}).stdout


def validate(root, base=None):
    history = root / "releases"
    require(not history.is_symlink(), "unsafe release tree")
    previous = None
    for folder in sorted((p for p in history.iterdir() if p.name != ".gitkeep"),
                         key=lambda p: key(p.name)):
        require(not folder.is_symlink() and {p.name for p in folder.iterdir()} ==
                {"CDE.md", "manifest.json"}, "unexpected release files")
        data = read(folder / "CDE.md")
        m = check_pair(read(folder / "manifest.json"), data)
        require(m["version"] == folder.name, "incorrect release folder")
        progression(previous, m)
        previous = m
    require(read(root / "manifest.json") == (encode(previous) if previous else EMPTY)
            and read(root / "CDE.md") == (data if previous else NOTICE), "stable entry point mismatch")
    if base:
        require(re.fullmatch(r"[0-9a-f]{40}|HEAD", base), "invalid base")
        for path in git(root, "ls-tree", "-r", "--name-only", base, "releases").decode().splitlines():
            require(read(root / path) == git(root, "show", f"{base}:{path}"), "immutable: " + path)
    return previous


def atomic(path, data):
    require(not path.is_symlink(), "refusing symlink")
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(data)
    os.replace(f.name, path)


def promote(root, candidate, version, approver, approval):
    old = validate(root)
    require(candidate.resolve().parent == (root / "drafts").resolve()
            and candidate.suffix == ".md" and candidate.name != "README.md", "use drafts/NAME.md")
    data = read(candidate)
    require(approval == digest(data), "explicit approval must match candidate SHA-256")
    day = datetime.now(timezone.utc).date().isoformat()
    m = manifest(data, version, day, approver)
    progression(old, m)
    log = read(root / "CHANGELOG.md")
    folder = root / "releases" / version
    folder.mkdir()
    for name, body in [("CDE.md", data), ("manifest.json", encode(m))]:
        atomic(folder / name, body)
        atomic(root / name, body)
    atomic(root / "CHANGELOG.md", log + f"\n- {day} [{version}]({m['release_path']}) approved by {approver}.\n".encode())
    return validate(root)


def latest(source):
    # Read both paths at one commit. Never check out or run fetched files.
    with tempfile.TemporaryDirectory() as tmp:
        git(tmp, "init", "--bare", "-q")
        git(tmp, "fetch", "--no-tags", "--depth=1", "--", source, "refs/heads/main")
        commit = git(tmp, "rev-parse", "FETCH_HEAD").decode().strip()

        def blob(path):
            return git(tmp, "show", f"{commit}:{path}")

        raw, data = blob("manifest.json"), blob("CDE.md")
        require(raw != EMPTY, "source has no approved release")
        m = check_pair(raw, data)
        require(blob(m["release_path"]) == data and
                blob(f"releases/{m['version']}/manifest.json") == raw, "broken archive")
        return m, data, commit


def cached(home):
    raw = read(home / "manifest.json")
    version = json.loads(raw)["version"]
    key(version)
    folder = home / "releases" / version
    require(not folder.is_symlink() and not folder.parent.is_symlink()
            and read(folder / "manifest.json") == raw, "damaged local archive")
    return check_pair(raw, read(folder / "CDE.md"))


def sync(home, source=None, replace=False):
    home.mkdir(mode=0o700, parents=True, exist_ok=True)
    config = home / "source"
    installing = source is not None
    if not installing:
        source = read(config).decode()
    require(source, "empty source")
    if not re.fullmatch(r"(https://github\.com/|git@github\.com:)[\w.-]+/[\w.-]+", source):
        require(installing or Path(source).is_absolute(), "unsafe cached source")
        path = Path(source).resolve()
        require(path.is_dir(), "use a local Git directory or GitHub URL")
        source = str(path)
    lock = home / ".sync-lock"
    lock.mkdir()
    try:
        require(replace or not config.exists() or read(config).decode() == source, "different source configured")
        old = cached(home) if (home / "manifest.json").exists() else None
        m, data, commit = latest(source)
        if old and old["version"] == m["version"]:
            require(old == m, "published version changed")
        else:
            progression(old, m)
        folder = home / "releases" / m["version"]
        require(not folder.parent.is_symlink() and not folder.is_symlink(), "unsafe cache path")
        if folder.exists():
            require(read(folder / "CDE.md") == data and read(folder / "manifest.json") == encode(m),
                    "cache collision")
        else:
            folder.parent.mkdir(exist_ok=True)
            with tempfile.TemporaryDirectory(dir=home) as tmp:
                stage = Path(tmp) / "release"
                stage.mkdir()
                atomic(stage / "CDE.md", data)
                atomic(stage / "manifest.json", encode(m))
                stage.rename(folder)
        if replace or not config.exists():
            atomic(config, source.encode())
        if old != m:
            atomic(home / "manifest.json", encode(m))
        return cached(home), commit
    finally:
        lock.rmdir()


def configure(home, project, client, check):
    # Scope discovery to a deliberately selected personal project.
    require(project.is_dir() and project.resolve() != Path.home(), "select an existing project")
    folder = project.resolve()
    for part in (".claude" if client == "claude-code" else ".agents", "skills", "cde"):
        folder = folder / part
        require(not folder.is_symlink(), "refusing linked configuration directory")
    target = folder / "SKILL.md"
    body = read(ROOT / "skills/cde/SKILL.md").decode()
    command = shlex.join(["python3", str(Path(__file__).resolve()), "--home", str(home), "pin"])
    expected = body.replace("python3 scripts/cde.py pin", command).encode()
    if not check and not folder.exists():
        folder.mkdir(parents=True)
        with target.open("xb") as f:
            f.write(expected)
    require(read(target) == expected, f"skill conflict at {target}, existing files preserved")
    print(target)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--home", type=Path, default=Path.home() / ".standards/cde")
    commands = cli.add_subparsers(dest="command", required=True)
    commands.add_parser("validate").add_argument("--base")
    release = commands.add_parser("release")
    release.add_argument("candidate", type=Path)
    release.add_argument("version")
    release.add_argument("--approver", required=True)
    release.add_argument("--approve-sha256", required=True)
    install = commands.add_parser("install")
    install.add_argument("--source", required=True)
    install.add_argument("--replace-source", action="store_true")
    commands.add_parser("sync")
    commands.add_parser("verify")
    commands.add_parser("version")
    commands.add_parser("pin").add_argument("--offline", action="store_true")
    for name in ("configure", "health"):
        sub = commands.add_parser(name)
        sub.add_argument("client", choices=CLIENTS)
        sub.add_argument("--project", type=Path, required=True)
    args = cli.parse_args()
    home = args.home.resolve()
    cmd = args.command
    freshness = "cached, freshness unknown"
    if cmd == "validate":
        m = validate(ROOT, args.base or "HEAD")
        require(not set(git(ROOT, "ls-files", "drafts").splitlines()) - {b"drafts/README.md"},
                "tracked draft")
        print("valid", m["version"] if m else "UNRELEASED")
        return
    if cmd == "release":
        lock = ROOT / "drafts/.release-lock"
        lock.mkdir()
        try:
            validate(ROOT, "HEAD")
            print(encode(promote(ROOT, args.candidate, args.version,
                                 args.approver, args.approve_sha256)).decode())
        finally:
            lock.rmdir()
        return
    if cmd in ("install", "sync", "health") or (cmd == "pin" and not args.offline):
        m, commit = sync(home, getattr(args, "source", None),
                          getattr(args, "replace_source", False))
        freshness = "fetched main@" + commit
    else:
        m = cached(home)
    if cmd in ("configure", "health"):
        configure(home, args.project, args.client, cmd == "health")
    print(json.dumps(dict(version=m["version"], sha256=m["sha256"], release_date=m["release_date"],
                          path=str(home / m["release_path"]), freshness=freshness)))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        sys.exit(f"CDE unavailable or invalid: {exc}. No current pin. For verified cache only use pin --offline.")
