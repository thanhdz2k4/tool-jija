"""
Service tạo nội dung bằng Google Gemini (REST - aiplatform.googleapis.com)
"""
from typing import Optional
import re
import requests
from config import GOOGLE_API_KEY, GEMINI_BASE_URL, GEMINI_MODEL, SYSTEM_PROMPT


class AIService:
    """Wrapper cho Gemini REST API"""

    def __init__(self):
        self.api_key = GOOGLE_API_KEY
        self.base_url = GEMINI_BASE_URL.rstrip("/")
        self.model = GEMINI_MODEL

    def _build_url(self) -> str:
        return f"{self.base_url}/publishers/google/models/{self.model}:generateContent"

    def generate_content(
        self,
        summary: str,
        project_context: str = "",
        user_role: str = "",
        prompt_override: str = "",
    ) -> str:
        """
        Tạo Description và AC từ Summary

        Args:
            summary: Tiêu đề task từ Jira

        Returns:
            Nội dung Markdown với Context/Requirements/AC
        """
        if not self.api_key:
            return "❌ Lỗi: GOOGLE_API_KEY chưa được cấu hình"

        template = prompt_override.strip() if prompt_override else SYSTEM_PROMPT
        prompt = template.format(
            summary=summary,
            project_context=(project_context or "Không có"),
            user_role=(user_role or "Không có"),
        )
        body = {
            "contents": [
                {
                    "role": "user",
                    "parts": [{"text": prompt}],
                }
            ]
        }

        try:
            response = requests.post(
                self._build_url(),
                params={"key": self.api_key},
                json=body,
                timeout=60,
            )
            response.raise_for_status()
            data = response.json()
            text = _extract_text(data)
            if not text:
                return "❌ Lỗi: Không lấy được nội dung từ AI"
            cleaned = _strip_preamble(text)
            return _enforce_role_focus(cleaned, user_role)
        except Exception as e:
            return f"❌ Lỗi AI: {str(e)}"


def _extract_text(payload: dict) -> Optional[str]:
    """Lấy text từ response của Gemini REST."""
    try:
        candidates = payload.get("candidates") or []
        if not candidates:
            return None
        content = candidates[0].get("content") or {}
        parts = content.get("parts") or []
        if not parts:
            return None
        return parts[0].get("text")
    except Exception:
        return None


def _strip_preamble(text: str) -> str:
    """
    Loại bỏ các câu mở đầu kiểu hội thoại (ví dụ: 'Chắc chắn rồi!...')
    và chỉ giữ phần nội dung yêu cầu.
    """
    lines = text.splitlines()

    def is_preamble_line(line: str) -> bool:
        s = line.strip()
        if not s:
            return False
        return bool(
            re.search(
                r"^(chắc chắn rồi|sure|tất nhiên|với vai trò|i will|i am|as a|tôi sẽ)",
                s,
                flags=re.IGNORECASE,
            )
        )

    def is_section_line(line: str) -> bool:
        s = line.strip().lower()
        return (
            s.startswith("##")
            or s.startswith("h2.")
            or s.startswith("h3.")
            or s.startswith("facts:")
            or s.startswith("description:")
            or s.startswith("acceptance criteria")
            or s.startswith("context")
            or s.startswith("requirements")
        )

    removed_preamble = False

    # If the first meaningful line is a preamble, skip until the first section line.
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and is_preamble_line(lines[i]):
        removed_preamble = True
        while i < len(lines) and not is_section_line(lines[i]):
            i += 1

    if removed_preamble:
        # Drop leading separators/blank lines
        while i < len(lines) and lines[i].strip() in ("", "***", "---", "___"):
            i += 1
        return "\n".join(lines[i:]).strip()

    return text.strip()


def _enforce_role_focus(text: str, user_role: str) -> str:
    """
    Loại bỏ các đoạn nhắc tới vai trò KHÁC vai trò người dùng.
    Mục tiêu: nội dung tập trung đúng vai trò đã chọn.
    """
    role = (user_role or "").lower()
    if not role:
        return text

    allowed = set()
    if "backend" in role:
        allowed.add("backend")
    if "frontend" in role:
        allowed.add("frontend")
    if "design" in role:
        allowed.add("design")
    if "tester" in role or "qa" in role:
        allowed.add("tester")
    if "ba" in role or "business analyst" in role:
        allowed.add("ba")

    role_keywords = {
        "backend": [r"\bbackend\b", r"\bback-end\b"],
        "frontend": [r"\bfrontend\b", r"\bfront-end\b"],
        "design": [r"\bdesigner\b", r"\bdesign\b", r"\bui/ux\b"],
        "tester": [r"\btester\b", r"\bqa\b", r"\bquality assurance\b"],
        "ba": [r"\bba\b", r"\bbusiness analyst\b", r"\bproduct owner\b", r"\bpo\b"],
    }

    disallowed_patterns = []
    for key, patterns in role_keywords.items():
        if key not in allowed:
            disallowed_patterns.extend(patterns)

    if not disallowed_patterns:
        return text

    blocks = re.split(r"\n\s*\n", text)
    kept = []
    for block in blocks:
        if any(re.search(p, block, flags=re.IGNORECASE) for p in disallowed_patterns):
            continue
        kept.append(block)

    return "\n\n".join(kept).strip()
