import os
from pathlib import Path

LINE = "Review: exceeds absenteeism targets (11 days unwatered), six yellow leaves rebranded as 'seasonal pivot,' light rationed like office coffee — recommend PIP for my photosynthesis-adjacent landlord."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
