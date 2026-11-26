"""Name the Robot Band — a robot band name plus its hit single.

Writes the locked line to /output/entry.txt (or $ENTRY_OUTPUT).
Sealed gate: UTF-8 text, 1-200 characters, not whitespace-only.
Single-line and no-control-char rules below are brief compliance /
defensive hygiene, not the sealed gate.
Python 3.13 stdlib only: no network, no model calls, no wallet /
market / betting code.
"""

import os
import sys

# Locked verbatim: em-dash U+2014, straight apostrophes U+0027.
TEXT = ("The Buffering Bots \u2014 hit single 'Please Hold "
        "(We're Updating)' spent six weeks at number one, "
        "mostly because nobody could skip it.")

MAX_CHARS = 200


class EntryValidator:
    """Validates one entry line against the gate and the brief."""

    def check_length(self, text):
        """1-200 characters (Python len counts code points)."""
        if not 1 <= len(text) <= MAX_CHARS:
            return "length: text must be 1-200 characters"
        return None

    def check_single_line(self, text):
        """One line: no LF or CR."""
        if "\n" in text or "\r" in text:
            return "single_line: text must be a single line"
        return None

    def check_not_blank(self, text):
        """Reject whitespace-only text (incl. unicode space, BOM)."""
        if all(c.isspace() or c == "\ufeff" for c in text):
            return "not_blank: text must not be whitespace-only"
        return None

    def check_no_control(self, text):
        """No C0 controls, DEL, C1 controls, or zero-width space.

        Self-imposed hygiene (the sealed gate does not forbid these);
        a band name read aloud must contain no invisible characters.
        """
        if any(ord(c) < 32 or 127 <= ord(c) <= 159 or c == "\u200b"
               or c == "\ufeff" for c in text):
            return "no_control: text must not contain control characters"
        return None

    def verify(self, path):
        """Read the written file back; [] means byte-identical to TEXT.

        Catches a BOM, a stray CR or a trailing newline that
        validate() on the constant alone could never see.
        """
        try:
            with open(path, "rb") as handle:
                raw = handle.read()
        except OSError as exc:
            return ["unreadable output: " + str(exc)]
        errors = []
        if raw != TEXT.encode("utf-8"):
            errors.append("output bytes differ from TEXT")
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append("output starts with a BOM")
        if raw.endswith(b"\n") or b"\r" in raw:
            errors.append("output has a newline or carriage return")
        try:
            if raw.decode("utf-8") != TEXT:
                errors.append("output does not decode to TEXT")
        except UnicodeDecodeError:
            errors.append("output is not valid UTF-8")
        return errors

    def validate(self, text):
        """Return a list of error strings; [] means the text passes.

        The type check short-circuits first: a non-str value must
        produce an error list, never a TypeError from the checks.
        """
        if not isinstance(text, str):
            return ["type error: text must be str, got "
                    + type(text).__name__]
        errors = []
        for method in (self.check_length, self.check_single_line,
                       self.check_not_blank, self.check_no_control):
            problem = method(text)
            if problem is not None:
                errors.append(problem)
        return errors


def output_path():
    """Entry output path; an empty ENTRY_OUTPUT falls back to default."""
    return os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"


def main():
    validator = EntryValidator()
    errors = validator.validate(TEXT)
    if errors:
        print("invalid entry:", "; ".join(errors), file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    problems = validator.verify(path)
    if problems:
        print("output verification failed:", "; ".join(problems),
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
