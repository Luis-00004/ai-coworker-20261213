"""AI Coworker One-Liner Sprint entry.

Writes one deterministic line to /output/entry.txt, atomically and with
explicit UTF-8 encoding (no trailing newline).
Falls back to ./output/entry.txt when /output is not writable (local runs).
"""

import os
import tempfile

LINE = "The model is ready. The access request is on approver 4 of 7."


def _write_atomically(target: str) -> None:
    """Write LINE to target atomically, creating its directory if needed.

    The bytes are written to a temporary file in the same directory and
    then moved into place with os.replace, so a reader never observes a
    partially written entry. Encoding is explicit UTF-8 and no trailing
    newline is added: the output is exactly the 61 bytes of LINE.
    """
    directory = os.path.dirname(target) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
            f.flush()
            os.fsync(f.fileno())
        # mkstemp creates the file mode 0600; make the entry readable
        # like a normally created file before moving it into place.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        # Never leave the temporary file behind on failure.
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    try:
        _write_atomically("/output/entry.txt")
    except OSError:
        # Local runs may not be able to create /output; fall back to a
        # ./output directory next to the working directory. If that also
        # fails, let the error propagate instead of hiding it.
        fallback = os.path.join(os.getcwd(), "output", "entry.txt")
        _write_atomically(fallback)


if __name__ == "__main__":
    main()
