#!/usr/bin/env python
"""Install OpenSpec Hermes skills into the active Hermes profile."""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE = REPO_ROOT / "skills" / "openspec"


def hermes_home() -> Path:
    env = os.environ.get("HERMES_HOME")
    if env:
        return Path(env).expanduser().resolve()
    return Path.home() / ".hermes"


def resolve_command(name: str) -> str | None:
    """Return an executable path, preferring Windows .cmd shims over MSYS shell scripts."""
    candidates = [name]
    if os.name == "nt":
        candidates = [f"{name}.cmd", f"{name}.exe", f"{name}.bat", name]
    for candidate in candidates:
        found = shutil.which(candidate)
        if found:
            return found
    return None


def run(cmd: list[str], cwd: Path | None = None, check: bool = True) -> subprocess.CompletedProcess[str]:
    resolved = resolve_command(cmd[0])
    if resolved:
        cmd = [resolved, *cmd[1:]]
    return subprocess.run(cmd, cwd=str(cwd) if cwd else None, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=check)


def command_exists(name: str) -> bool:
    return resolve_command(name) is not None


def install_openspec() -> None:
    if command_exists("openspec"):
        print(run(["openspec", "--version"], check=False).stdout.strip() or "openspec found")
        return
    if not command_exists("npm"):
        raise SystemExit("npm is required to install @fission-ai/openspec")
    print("Installing @fission-ai/openspec globally...")
    print(run(["npm", "install", "-g", "@fission-ai/openspec@latest"]).stdout)


def install_skills(destination_root: Path, force: bool) -> list[Path]:
    if not SOURCE.exists():
        raise SystemExit(f"Missing source skills: {SOURCE}")
    target_category = destination_root / "skills" / "openspec"
    target_category.mkdir(parents=True, exist_ok=True)
    installed: list[Path] = []
    for src_skill in sorted(SOURCE.iterdir()):
        if not src_skill.is_dir():
            continue
        dst = target_category / src_skill.name
        if dst.exists() and force:
            shutil.rmtree(dst)
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_skill / "SKILL.md", dst / "SKILL.md")
        installed.append(dst)
    return installed


def bootstrap_project(path: Path) -> None:
    if not command_exists("openspec"):
        raise SystemExit("openspec CLI not found. Re-run with --with-openspec or install it with npm.")
    path.mkdir(parents=True, exist_ok=True)
    if not (path / "openspec").exists():
        print(run(["openspec", "init", "--tools", "none"], cwd=path).stdout)
    else:
        print(f"OpenSpec already initialized at {path / 'openspec'}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Install OpenSpec skills for Hermes")
    parser.add_argument("--hermes-home", type=Path, default=hermes_home(), help="Hermes profile home, default: $HERMES_HOME or ~/.hermes")
    parser.add_argument("--with-openspec", action="store_true", help="Install @fission-ai/openspec globally with npm if missing")
    parser.add_argument("--bootstrap-project", type=Path, help="Run `openspec init --tools none` in this project if needed")
    parser.add_argument("--force", action="store_true", help="Replace existing installed skill directories")
    args = parser.parse_args()
    if args.with_openspec:
        install_openspec()
    installed = install_skills(args.hermes_home.expanduser().resolve(), args.force)
    print(f"Installed {len(installed)} OpenSpec Hermes skills into {args.hermes_home / 'skills' / 'openspec'}")
    for path in installed:
        print(f"- {path.name}")
    if args.bootstrap_project:
        bootstrap_project(args.bootstrap_project.expanduser().resolve())
    print("Done. Start a new Hermes session or run /reload-skills if already inside Hermes.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
