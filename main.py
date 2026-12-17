"""Acting Manager, Denies Everything.

The out-of-office auto-reply a cat leaves while its human is on vacation.
"""

from pathlib import Path

LINE = (
    "Auto-reply: my human is on vacation, so I am in charge now. "
    "Your email has been knocked off the desk, and I will deny "
    "everything when they return."
)


def check_gate(line: str) -> None:
    """Hold the reply to the bounty gate: one line, 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError("auto-reply must be 1-200 characters")
    if "\n" in line or not line.strip():
        raise ValueError("auto-reply must be one non-blank line")


def main() -> None:
    check_gate(LINE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    staging = output_dir / ".entry.txt.tmp"
    staging.write_bytes(payload)
    staging.replace(output_dir / "entry.txt")
    if (output_dir / "entry.txt").read_bytes() != payload:
        raise RuntimeError("entry.txt readback did not match the auto-reply")


if __name__ == "__main__":
    main()
