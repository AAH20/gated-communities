"""Sanitize middleware.

Provides input sanitization for XSS prevention and control-character removal.
"""

from __future__ import annotations

import bleach
import re

# Control characters and null bytes to strip (all C0 controls + DEL)
_CONTROL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f]")


def sanitize_string(value: str) -> str:
    """Sanitize a string value.

    Removes HTML tags, null bytes, and control characters so the value is safe
    to store and render. Equivalent to ``bleach.clean`` with no allowed tags
    plus control-character filtering.
    """
    if not isinstance(value, str):
        return value

    # Strip all HTML tags (bleach with tags=[] removes markup, keeps text)
    sanitized = bleach.clean(value, tags=[], attributes={}, strip=True)

    # Remove null bytes and control characters
    sanitized = _CONTROL_CHARS_RE.sub("", sanitized)

    return sanitized.strip()


def sanitize_html(value: str | None) -> str | None:
    """Sanitize rich text input — allows safe HTML tags only."""
    if value is None:
        return None
    return bleach.clean(
        value,
        tags=[
            "p",
            "br",
            "strong",
            "em",
            "u",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "h6",
            "ul",
            "ol",
            "li",
            "a",
            "blockquote",
            "code",
            "pre",
        ],
        attributes={"a": ["href", "title"]},
        protocols=["http", "https", "mailto"],
        strip=True,
    )
