import os
import platform
import re
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "static-analysis.md"
CHECKS = (
    ("Black", ["black", "--check", "--diff", "."]),
    ("Flake8", ["flake8", "src", "--extend-ignore=CCR001"]),
    (
        "Flake8 Cognitive Complexity",
        ["flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"],
    ),
    ("Pyrefly", ["pyrefly", "check", "--config", "pyrefly.toml"]),
    ("Vulture", ["vulture", "src", "vulture_whitelist.py"]),
    ("Bandit", ["bandit", "-r", "src"]),
    ("pytest", ["pytest", "-q"]),
)


def render_output(output: str) -> str:
    if not output.strip():
        return "Вывод отсутствует.\n"
    longest_backticks = max(map(len, re.findall(r"`+", output)), default=0)
    fence = "`" * max(3, longest_backticks + 1)
    return f"{fence}text\n{output.rstrip()}\n{fence}\n"


def main() -> int:
    sections = []
    results = []
    environment = {
        **os.environ,
        "PYTHONUTF8": "1",
        "NO_COLOR": "1",
        "PATH": os.pathsep.join((str(Path(sys.executable).parent), os.environ["PATH"])),
    }
    for label, args in CHECKS:
        command = f"python -m {shlex.join(args)}"
        print(f"{label}: {command}", flush=True)
        result = subprocess.run(
            [sys.executable, "-m", *args],
            cwd=ROOT,
            env=environment,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        print(f"Код возврата: {result.returncode}", flush=True)
        results.append((label, result.returncode))
        sections.append(
            f"## {label}\n\n"
            f"`{command}`\n\n"
            f"Код возврата: **{result.returncode}**\n\n"
            f"{render_output(result.stdout)}"
        )

    rows = "\n".join(f"| {label} | {code} |" for label, code in results)
    report = (
        "# Фактический отчёт по статическому анализу\n\n"
        f"Среда: {platform.system()}, Python {platform.python_version()}.\n\n"
        "| Проверка | Код возврата |\n"
        "| --- | ---: |\n"
        f"{rows}\n\n" + "\n".join(sections)
    )
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(report, encoding="utf-8")
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(summary).open("a", encoding="utf-8") as file:
            file.write(report)

    return int(any(code != 0 for _, code in results))


if __name__ == "__main__":
    raise SystemExit(main())
