import bleach
import re

BLOCKED_PATTERNS = [
    r"ignore previous instructions",
    r"system prompt",
    r"delete database",
    r"shutdown",
    r"<script>",
    r"DROP TABLE",
]


def sanitize_input(text):
    cleaned = bleach.clean(text)

    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, cleaned, re.IGNORECASE):
            return None

    return cleaned