import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent
VALID_DIR = BASE_DIR / "tests" / "valid_tests"
INVALID_DIR = BASE_DIR / "tests" / "invalid_tests"


def run_test(file_path, should_pass):
    result = subprocess.run(
        [sys.executable, str(BASE_DIR / "main.py"), str(file_path)],
        capture_output=True,
        text=True,
        encoding="utf-8"
    )

    passed = (result.returncode == 0) == should_pass
    status = "PASS" if passed else "FAIL"

    print(f"[{status}] {file_path.name}")

    if not passed:
        print(result.stdout)
        print(result.stderr)

    return passed


def main():
    total = 0
    passed = 0

    for folder, should_pass in [
        (VALID_DIR, True),
        (INVALID_DIR, False)
    ]:
        for file_path in sorted(folder.glob("*.sirl")):
            total += 1
            if run_test(file_path, should_pass):
                passed += 1

    print("\n========== TEST SUMMARY ==========")
    print(f"Total tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")
    print("==================================")

    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
