#!/usr/bin/env python3
from pathlib import Path
import os
import sys

LINE = "Bitcoin closes next Friday at $49,760: extreme fear and crowded shorts under the round number squeeze before the Bank of Japan decision can scare anyone out."
LINE_BYTES = LINE.encode("utf-8")


def write_or_accept(file_path: Path) -> None:
    try:
        file_path.write_bytes(LINE_BYTES)
    except OSError as write_error:
        try:
            if file_path.read_bytes() == LINE_BYTES:
                return
        except OSError:
            pass
        raise OSError(f"failed to write {file_path}: {write_error}") from write_error


def main() -> int:
    repository = Path(__file__).resolve().parent
    try:
        local_dir = repository / "output"
        local_dir.mkdir(parents=True, exist_ok=True)
        grader_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
        try:
            grader_dir.mkdir(parents=True, exist_ok=True)
        except OSError as error:
            raise OSError(f"failed to write {grader_dir / 'entry.txt'}: {error}") from error
        write_or_accept(local_dir / "entry.txt")
        write_or_accept(grader_dir / "entry.txt")
        print(len(LINE))
        return 0
    except OSError as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
