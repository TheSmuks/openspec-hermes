from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills" / "openspec"
REQUIRED = {
    "openspec", "openspec-cli", "openspec-customize", "openspec-quick-path", "openspec-expanded-path", "openspec-ship-change", "openspec-explore", "openspec-propose",
    "openspec-new-change", "openspec-continue-change", "openspec-ff-change", "openspec-apply-change",
    "openspec-verify-change", "openspec-sync-specs", "openspec-archive-change",
    "openspec-bulk-archive-change", "openspec-onboard",
}
WORKFLOWS = {
    "/opsx:explore": "openspec-explore", "/opsx:propose": "openspec-propose", "/opsx:new": "openspec-new-change",
    "/opsx:continue": "openspec-continue-change", "/opsx:ff": "openspec-ff-change", "/opsx:apply": "openspec-apply-change",
    "/opsx:verify": "openspec-verify-change", "/opsx:sync": "openspec-sync-specs", "/opsx:archive": "openspec-archive-change",
    "/opsx:bulk-archive": "openspec-bulk-archive-change", "/opsx:onboard": "openspec-onboard",
}

def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def test_required_skills() -> None:
    found = {p.name for p in SKILLS.iterdir() if p.is_dir()}
    assert REQUIRED == found, f"skill mismatch missing={sorted(REQUIRED-found)} extra={sorted(found-REQUIRED)}"
    for name in REQUIRED:
        text = read(SKILLS / name / "SKILL.md")
        assert text.startswith("---" + chr(10)), name
        assert f"name: {name}" in text, name
        assert "openspec --version" in text, name
        assert "platforms: [windows, macos, linux]" in text, name
        assert "category: software-development" in text, name

def test_command_map_complete() -> None:
    texts = {
        "README": read(ROOT / "README.md"),
        "command-map": read(ROOT / "docs" / "command-map.md"),
        "overview": read(SKILLS / "openspec" / "SKILL.md"),
    }
    for command, skill in WORKFLOWS.items():
        for label, text in texts.items():
            assert command in text, f"{command} missing from {label}"
            assert skill in text, f"{skill} missing from {label}"
    for aggregate in ["openspec-quick-path", "openspec-expanded-path", "openspec-ship-change"]:
        assert aggregate in texts["README"], aggregate
        assert aggregate in texts["command-map"], aggregate
        assert aggregate in texts["overview"], aggregate

def test_install_wrappers_exist() -> None:
    for script in [ROOT / "scripts" / "install.sh", ROOT / "scripts" / "install.ps1"]:
        text = read(script)
        assert "raw.githubusercontent.com" in text or "github.com" in text
        assert "scripts/install.py" in text

def test_installer_to_temp_home() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "install.py"), "--hermes-home", str(tmp_path)], text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True)
        assert "Installed" in result.stdout
        for name in REQUIRED:
            assert (tmp_path / "skills" / "openspec" / name / "SKILL.md").exists(), name

def test_compliance_doc_exists() -> None:
    text = read(ROOT / "docs" / "hermes-compliance.md")
    assert "hermes skills tap add TheSmuks/openspec-hermes" in text
    assert "Compliance checklist" in text

def test_no_placeholder_language() -> None:
    forbidden = ["TODO", "TBD", "not implemented", "basic functionality only"]
    for path in list(SKILLS.glob("*/SKILL.md")) + [ROOT / "README.md", ROOT / "docs" / "command-map.md"]:
        text = read(path)
        for token in forbidden:
            assert token not in text, f"{token} found in {path}"

def run_all() -> None:
    tests = [obj for name, obj in globals().items() if name.startswith("test_") and callable(obj)]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
    print(f"PASS {len(tests)} tests")

if __name__ == "__main__":
    run_all()
