"""
Chuyển đổi Markdown sang Jira Wiki Markup
"""
import re
from typing import Tuple


def markdown_to_wiki(markdown_text: str) -> str:
    """
    Chuyển đổi Markdown sang Jira Wiki Markup

    Jira Server v10007 sử dụng Wiki Markup, không phải Markdown.

    Args:
        markdown_text: Nội dung Markdown từ AI

    Returns:
        Nội dung Wiki Markup cho Jira
    """
    result = markdown_text

    # Headers (xử lý theo thứ tự h3 → h2 → h1)
    result = re.sub(r"^### (.+)$", r"h3. \1", result, flags=re.MULTILINE)
    result = re.sub(r"^## (.+)$", r"h2. \1", result, flags=re.MULTILINE)
    result = re.sub(r"^# (.+)$", r"h1. \1", result, flags=re.MULTILINE)

    # Bold: **text** → *text*
    result = re.sub(r"\*\*(.+?)\*\*", r"*\1*", result)

    # Unordered lists: - item → * item
    result = re.sub(r"^- (.+)$", r"* \1", result, flags=re.MULTILINE)

    # Checklist unchecked: - [ ] → * (!)
    result = re.sub(r"^\* \[ \] (.+)$", r"* (!) \1", result, flags=re.MULTILINE)

    # Checklist checked: - [x] → * (/)
    result = re.sub(r"^\* \[x\] (.+)$", r"* (/) \1", result, flags=re.MULTILINE)

    # Code blocks: ```lang → {code:lang}
    result = re.sub(
        r"```(\w*)\n(.*?)```",
        r"{code:\1}\n\2{code}",
        result,
        flags=re.DOTALL,
    )

    # Inline code: `text` → {{text}}
    result = re.sub(r"`([^`]+)`", r"{{\1}}", result)

    # Links: [text](url) → [text|url]
    result = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"[\1|\2]", result)

    return result


def split_markdown_sections(markdown_text: str) -> Tuple[str, str]:
    """
    Tách nội dung Markdown AI thành:
    - Description: Context + Requirements
    - Acceptance Criteria: chỉ phần AC
    """
    text = (markdown_text or "").strip()
    if not text:
        return "", ""

    def normalize_heading(heading: str) -> str | None:
        h = heading.strip().lower().rstrip(":")
        if "acceptance" in h and "criteria" in h:
            return "acceptance_criteria"
        if h.startswith("context"):
            return "context"
        if h.startswith("requirement"):
            return "requirements"
        return None

    buckets = {
        "context": [],
        "requirements": [],
        "acceptance_criteria": [],
        "_other": [],
    }
    current = None

    for line in text.splitlines():
        match = re.match(r"^\s*#{2,3}\s+(.+)$", line)
        if match:
            key = normalize_heading(match.group(1))
            if key:
                current = key
                continue
            current = "_other"
            buckets["_other"].append(line)
            continue

        if current:
            buckets[current].append(line)
        else:
            buckets["_other"].append(line)

    def join(lines: list[str]) -> str:
        return "\n".join(lines).strip()

    context = join(buckets["context"])
    requirements = join(buckets["requirements"])
    ac = join(buckets["acceptance_criteria"])
    other = join(buckets["_other"])

    description_parts = []
    if context:
        description_parts.append("## Context\n" + context)
    if requirements:
        description_parts.append("## Requirements\n" + requirements)
    description = "\n\n".join(description_parts).strip()

    if not description and other:
        description = other

    if not description and not ac:
        return text, ""

    return description, ac
