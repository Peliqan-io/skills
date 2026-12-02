"""Build peliqan-microsoft-copilot.zip: every skill in one skill, for Microsoft Copilot.

Microsoft Copilot keeps each uploaded skill on its own, but audit, support and
connection-health read files from the other skills. So the zip holds one skill,
`peliqan` (microsoft-copilot/SKILL.md at the root), with each skill as a
subfolder. Their SKILL.md becomes GUIDE.md, so only the root counts as a skill.

    python3 microsoft-copilot/build.py [out.zip]
"""
import pathlib
import subprocess
import sys
import zipfile

root = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "dist" / "peliqan-microsoft-copilot.zip"
files = subprocess.run(["git", "ls-files", "skills"], cwd=root, capture_output=True,
                       text=True, check=True).stdout.split()

out.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(root / "microsoft-copilot" / "SKILL.md", "SKILL.md")
    for f in files:
        name = f.removeprefix("skills/").replace("/SKILL.md", "/GUIDE.md")
        z.writestr(name, (root / f).read_bytes().replace(b"SKILL.md", b"GUIDE.md"))
print(f"{out}: {len(files) + 1} files")
