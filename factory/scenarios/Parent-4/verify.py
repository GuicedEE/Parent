"""Run from any directory with Python 3 and Maven on PATH."""
from pathlib import Path
import shutil
import subprocess
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parent
report = root / "target/site/jacoco/jacoco.xml"
for profiles, expected in [
    ("corrected", [0, 0]),
    ("coverage,override", [0, 1]),
    ("coverage", [1, 1]),
    ("coverage,corrected", [1, 1]),
]:
    run = subprocess.run(
        [shutil.which("mvn"), "-B", "-ntp", "-nsu", "clean", "verify", "-P" + profiles],
        cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace"
    )
    if run.returncode:
        raise SystemExit(run.stdout)
    forks = [line for line in run.stdout.splitlines() if "fork arguments [" in line]
    assert [line.count("-javaagent:") for line in forks] == expected, forks
    if profiles != "coverage":
        assert "--add-opens=java.base/java.lang=ALL-UNNAMED" in forks[0]
    if any(expected):
        lines = ET.parse(report).findall("./package/sourcefile[@name='Example.java']/line")
        covered = {int(line.get("nr")) for line in lines if int(line.get("ci"))}
        assert covered == ({4, 5} if expected[0] else {5}), covered
    else:
        assert not report.exists()
    print(profiles, "passed", flush=True)
