"""Strip accidental markdown fences from model output."""

from __future__ import annotations

import re


def strip_markdown_fences(text: str) -> str:
    t = text.strip()
    # ```python ... ``` or ``` ... ```
    m = re.match(r"^```(?:\w+)?\s*\n(.*)\n```\s*$", t, flags=re.DOTALL)
    if m:
        return m.group(1).strip()
    if t.startswith("```"):
        t = re.sub(r"^```(?:\w+)?\s*\n?", "", t)
        t = re.sub(r"\n```\s*$", "", t)
    return t.strip()
