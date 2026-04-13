"""Input validation and sanitization to reduce prompt-injection risk."""

from __future__ import annotations

import re
from dataclasses import dataclass

# Reasonable defaults; tune for your environment.
MAX_BYTES = 120_000
MAX_LINES = 4_000

# Patterns often used in prompt-injection attempts (heuristic, not exhaustive).
_SUSPICIOUS_PATTERNS = (
    r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions",
    r"disregard\s+(the\s+)?(system|developer)\s+message",
    r"you\s+are\s+now\s+(in\s+)?(developer|debug|admin)\s+mode",
    r"<\s*/?\s*system\s*>",
    r"\[INST\]",
)


@dataclass(frozen=True)
class ValidationResult:
    ok: bool
    message: str
    sanitized: str


def _strip_control_chars(text: str) -> str:
    # Remove NUL and other C0 controls except tab/newline/carriage return.
    return "".join(
        ch for ch in text if ch == "\t" or ch == "\n" or ch == "\r" or ord(ch) >= 32
    )


def validate_and_sanitize(raw: str, path_hint: str = "") -> ValidationResult:
    """
    Validate size/structure and apply light sanitization.

    Full prevention of prompt injection is not possible with heuristics alone;
    we combine: size limits, control-char stripping, suspicious-phrase checks,
    and prompt design (delimited untrusted payload + fixed system policy).
    """
    if not raw.strip():
        return ValidationResult(False, "Input is empty.", "")

    byte_len = len(raw.encode("utf-8", errors="strict"))
    if byte_len > MAX_BYTES:
        return ValidationResult(
            False,
            f"File too large ({byte_len} bytes > {MAX_BYTES}). Split the file or raise MAX_BYTES.",
            "",
        )

    line_count = raw.count("\n") + (0 if raw.endswith("\n") else 1)
    if line_count > MAX_LINES:
        return ValidationResult(
            False,
            f"Too many lines ({line_count} > {MAX_LINES}). Split the file or raise MAX_LINES.",
            "",
        )

    cleaned = _strip_control_chars(raw)

    lowered = cleaned.lower()
    for pat in _SUSPICIOUS_PATTERNS:
        if re.search(pat, lowered, flags=re.IGNORECASE):
            label = f" ({path_hint})" if path_hint else ""
            return ValidationResult(
                False,
                f"Rejected{label}: content matches a known prompt-injection heuristic pattern. "
                "Remove instructional/meta text unrelated to the program under review.",
                "",
            )

    return ValidationResult(True, "OK", cleaned)
