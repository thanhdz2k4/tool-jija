"""
Service kết nối và thao tác với Jira API
"""
from atlassian import Jira
from typing import List, Dict, Optional


class JiraService:
    """Wrapper cho Jira API"""

    def __init__(self, url: str, username: str = None, token: str = None):
        self.url = url
        self.username = username
        self.token = token
        self.client: Optional[Jira] = None

    def authenticate(self, username: str, token: str) -> bool:
        """
        Xác thực với Jira Server

        Args:
            username: Jira username
            token: API Token hoặc password

        Returns:
            True nếu thành công, False nếu thất bại
        """
        try:
            self.client = Jira(
                url=self.url,
                username=username,
                password=token,
            )
            # Test connection bằng cách lấy thông tin user
            self.client.myself()
            self.username = username
            self.token = token
            return True
        except Exception as e:
            print(f"Authentication failed: {e}")
            return False

    def get_my_issues(self, max_results: int = 50) -> List[Dict]:
        """
        Lấy danh sách issues được gán cho user đang đăng nhập

        Args:
            max_results: Số lượng tối đa issues trả về

        Returns:
            List các issue dạng dict với key, summary, status
        """
        if not self.client:
            return []

        try:
            # JQL query lấy issues assigned to me, chưa done
            jql = "assignee = currentUser() AND status != Done ORDER BY updated DESC"

            issues = self.client.jql(jql, limit=max_results)

            result = []
            for issue in issues.get("issues", []):
                result.append(
                    {
                        "key": issue["key"],
                        "summary": issue["fields"]["summary"],
                        "status": issue["fields"]["status"]["name"],
                        "description": issue["fields"].get("description", ""),
                    }
                )

            return result
        except Exception as e:
            print(f"Error fetching issues: {e}")
            return []

    def get_issue(self, key: str) -> Optional[Dict]:
        """
        Lấy chi tiết một issue theo key

        Args:
            key: Issue key (VD: AR-483)

        Returns:
            Dict chứa thông tin issue hoặc None
        """
        if not self.client:
            return None

        try:
            return self.client.issue(key)
        except Exception as e:
            print(f"Error fetching issue {key}: {e}")
            return None

    def update_issue(
        self, key: str, description: str, ac_field_id: str, ac_content: str
    ) -> bool:
        """
        Cập nhật Description và Acceptance Criteria của issue

        Args:
            key: Issue key
            description: Nội dung Description mới
            ac_field_id: ID của custom field Acceptance Criteria
            ac_content: Nội dung AC mới

        Returns:
            True nếu thành công
        """
        if not self.client:
            return False

        try:
            fields = {"description": description}
            if ac_field_id and ac_content and ac_content.strip():
                fields[ac_field_id] = ac_content
            self.client.update_issue_field(key, fields)
            return True
        except Exception as e:
            print(f"Error updating issue {key}: {e}")
            return False
