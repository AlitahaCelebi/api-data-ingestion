"""
GitHub API Client
"""
from typing import List, Dict, Any
from base_client import BaseAPIClient
import logging
import os
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class GitHubClient(BaseAPIClient):
    """Client for GitHub REST API"""

    def __init__(self, token: str = None):
        token = token or os.getenv('GITHUB_TOKEN')
        super().__init__(
            base_url='https://api.github.com',
            api_key=token
        )

    def get_repositories(
        self,
        org: str,
        limit: int = 100,
        sort: str = 'updated'
    ) -> List[Dict[str, Any]]:
        """
        Get repositories for an organization

        Args:
            org: Organization name
            limit: Maximum number of repositories
            sort: Sort by (updated, created, pushed, full_name)

        Returns:
            List of repository data
        """
        repos = []
        page = 1
        per_page = min(limit, 100)

        while len(repos) < limit:
            params = {
                'page': page,
                'per_page': per_page,
                'sort': sort
            }

            data = self.get(f'orgs/{org}/repos', params=params)

            if not data:
                break

            repos.extend(data)
            logger.info(f"Fetched {len(data)} repositories (total: {len(repos)})")

            if len(data) < per_page:
                break

            page += 1

        return repos[:limit]

    def get_commits(self, owner: str, repo: str, since: str = None) -> List[Dict]:
        """
        Get commits for a repository

        Args:
            owner: Repository owner
            repo: Repository name
            since: Only commits after this date (ISO 8601)

        Returns:
            List of commits
        """
        params = {}
        if since:
            params['since'] = since

        commits = self.get(f'repos/{owner}/{repo}/commits', params=params)
        logger.info(f"Fetched {len(commits)} commits from {owner}/{repo}")

        return commits

    def get_issues(self, owner: str, repo: str, state: str = 'open') -> List[Dict]:
        """
        Get issues for a repository

        Args:
            owner: Repository owner
            repo: Repository name
            state: Issue state (open, closed, all)

        Returns:
            List of issues
        """
        params = {'state': state}
        issues = self.get(f'repos/{owner}/{repo}/issues', params=params)
        logger.info(f"Fetched {len(issues)} {state} issues")

        return issues
