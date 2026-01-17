from atlassian import Jira, Confluence
from src.core.config import get_settings

settings = get_settings()

class AtlassianClient:
    def __init__(self):
        self.jira = Jira(
            url=settings.atlassian_url,
            username=settings.atlassian_username,
            password=settings.atlassian_api_token,
            cloud=True
        )
        self.confluence = Confluence(
            url=settings.atlassian_url,
            username=settings.atlassian_username,
            password=settings.atlassian_api_token,
            cloud=True
        )

    def get_jira_issue(self, issue_key: str):
        """Get Jira issue details."""
        return self.jira.issue(issue_key)

    def get_jira_comments(self, issue_key: str):
        """Get comments for a Jira issue."""
        return self.jira.issue_get_comments(issue_key)

    def get_confluence_page(self, page_id: str):
        """Get Confluence page details."""
        return self.confluence.get_page_by_id(page_id, expand='body.storage')

    def create_confluence_page(self, space: str, title: str, body: str, parent_id=None):
        """Create a new page in Confluence."""
        return self.confluence.create_page(
            space=space,
            title=title,
            body=body,
            parent_id=parent_id,
            representation='storage'
        )

    def create_jira_issue(self, project_key: str, summary: str, description: str, issue_type: str = "Task"):
        """Create a new Jira issue."""
        fields = {
            "project": {"key": project_key},
            "summary": summary,
            "description": description,
            "issuetype": {"name": issue_type},
        }
        return self.jira.create_issue(fields=fields)
