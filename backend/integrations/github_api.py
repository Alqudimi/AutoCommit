"""
GitHub API integration module for AutoCommit application.
Developed by Alqudimi Technology - All rights reserved.
"""

import os
import requests
from github import Github
from typing import List, Dict, Optional, Any
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class GitHubAPI:
    """GitHub API wrapper for AutoCommit functionality."""
    
    def __init__(self, token: str = None):
        """Initialize GitHub API client."""
        self.token = token or os.environ.get('GITHUB_TOKEN')
        if not self.token:
            raise ValueError("GitHub token is required")
        
        self.github = Github(self.token)
        self.headers = {
            'Authorization': f'token {self.token}',
            'Accept': 'application/vnd.github.v3+json'
        }
    
    def get_repository(self, repo_name: str):
        """Get repository object."""
        try:
            return self.github.get_repo(repo_name)
        except Exception as e:
            logger.error(f"Error getting repository {repo_name}: {e}")
            return None
    
    def get_commits(self, repo_name: str, since: datetime = None, until: datetime = None) -> List[Dict]:
        """Get commits from repository within date range."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return []
            
            commits = []
            for commit in repo.get_commits(since=since, until=until):
                commits.append({
                    'sha': commit.sha,
                    'message': commit.commit.message,
                    'author': commit.commit.author.name,
                    'date': commit.commit.author.date,
                    'url': commit.html_url,
                    'stats': {
                        'additions': commit.stats.additions,
                        'deletions': commit.stats.deletions,
                        'total': commit.stats.total
                    }
                })
            
            return commits
        except Exception as e:
            logger.error(f"Error getting commits for {repo_name}: {e}")
            return []
    
    def get_issues(self, repo_name: str, state: str = 'all', since: datetime = None) -> List[Dict]:
        """Get issues from repository."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return []
            
            issues = []
            for issue in repo.get_issues(state=state, since=since):
                if not issue.pull_request:  # Exclude pull requests
                    issues.append({
                        'number': issue.number,
                        'title': issue.title,
                        'body': issue.body,
                        'state': issue.state,
                        'created_at': issue.created_at,
                        'updated_at': issue.updated_at,
                        'closed_at': issue.closed_at,
                        'assignees': [assignee.login for assignee in issue.assignees],
                        'labels': [label.name for label in issue.labels],
                        'url': issue.html_url
                    })
            
            return issues
        except Exception as e:
            logger.error(f"Error getting issues for {repo_name}: {e}")
            return []
    
    def get_pull_requests(self, repo_name: str, state: str = 'all', since: datetime = None) -> List[Dict]:
        """Get pull requests from repository."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return []
            
            prs = []
            for pr in repo.get_pulls(state=state):
                if since and pr.created_at < since:
                    continue
                
                prs.append({
                    'number': pr.number,
                    'title': pr.title,
                    'body': pr.body,
                    'state': pr.state,
                    'created_at': pr.created_at,
                    'updated_at': pr.updated_at,
                    'closed_at': pr.closed_at,
                    'merged_at': pr.merged_at,
                    'assignees': [assignee.login for assignee in pr.assignees],
                    'reviewers': [reviewer.login for reviewer in pr.requested_reviewers],
                    'labels': [label.name for label in pr.labels],
                    'url': pr.html_url,
                    'head_branch': pr.head.ref,
                    'base_branch': pr.base.ref
                })
            
            return prs
        except Exception as e:
            logger.error(f"Error getting pull requests for {repo_name}: {e}")
            return []
    
    def create_issue(self, repo_name: str, title: str, body: str = None, 
                    assignees: List[str] = None, labels: List[str] = None) -> Optional[Dict]:
        """Create a new issue."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return None
            
            issue = repo.create_issue(
                title=title,
                body=body or "",
                assignees=assignees or [],
                labels=labels or []
            )
            
            return {
                'number': issue.number,
                'title': issue.title,
                'url': issue.html_url
            }
        except Exception as e:
            logger.error(f"Error creating issue in {repo_name}: {e}")
            return None
    
    def close_issue(self, repo_name: str, issue_number: int, comment: str = None) -> bool:
        """Close an issue."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return False
            
            issue = repo.get_issue(issue_number)
            
            if comment:
                issue.create_comment(comment)
            
            issue.edit(state='closed')
            return True
        except Exception as e:
            logger.error(f"Error closing issue #{issue_number} in {repo_name}: {e}")
            return False
    
    def create_pull_request(self, repo_name: str, title: str, head: str, base: str,
                           body: str = None, reviewers: List[str] = None) -> Optional[Dict]:
        """Create a new pull request."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return None
            
            pr = repo.create_pull(
                title=title,
                body=body or "",
                head=head,
                base=base
            )
            
            if reviewers:
                pr.create_review_request(reviewers=reviewers)
            
            return {
                'number': pr.number,
                'title': pr.title,
                'url': pr.html_url
            }
        except Exception as e:
            logger.error(f"Error creating pull request in {repo_name}: {e}")
            return None
    
    def merge_pull_request(self, repo_name: str, pr_number: int, 
                          merge_method: str = 'merge') -> bool:
        """Merge a pull request."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return False
            
            pr = repo.get_pull(pr_number)
            
            if pr.mergeable and not pr.merged:
                pr.merge(merge_method=merge_method)
                return True
            
            return False
        except Exception as e:
            logger.error(f"Error merging pull request #{pr_number} in {repo_name}: {e}")
            return False
    
    def add_labels_to_issue(self, repo_name: str, issue_number: int, labels: List[str]) -> bool:
        """Add labels to an issue."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return False
            
            issue = repo.get_issue(issue_number)
            issue.add_to_labels(*labels)
            return True
        except Exception as e:
            logger.error(f"Error adding labels to issue #{issue_number} in {repo_name}: {e}")
            return False
    
    def assign_issue(self, repo_name: str, issue_number: int, assignees: List[str]) -> bool:
        """Assign users to an issue."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return False
            
            issue = repo.get_issue(issue_number)
            issue.add_to_assignees(*assignees)
            return True
        except Exception as e:
            logger.error(f"Error assigning issue #{issue_number} in {repo_name}: {e}")
            return False
    
    def get_repository_stats(self, repo_name: str, days: int = 7) -> Dict[str, Any]:
        """Get repository statistics for the specified number of days."""
        try:
            since = datetime.now() - timedelta(days=days)
            
            commits = self.get_commits(repo_name, since=since)
            issues = self.get_issues(repo_name, since=since)
            prs = self.get_pull_requests(repo_name, since=since)
            
            # Calculate statistics
            stats = {
                'commits': {
                    'total': len(commits),
                    'authors': len(set(commit['author'] for commit in commits)),
                    'additions': sum(commit['stats']['additions'] for commit in commits),
                    'deletions': sum(commit['stats']['deletions'] for commit in commits)
                },
                'issues': {
                    'total': len(issues),
                    'open': len([i for i in issues if i['state'] == 'open']),
                    'closed': len([i for i in issues if i['state'] == 'closed'])
                },
                'pull_requests': {
                    'total': len(prs),
                    'open': len([pr for pr in prs if pr['state'] == 'open']),
                    'merged': len([pr for pr in prs if pr['merged_at'] is not None]),
                    'closed': len([pr for pr in prs if pr['state'] == 'closed'])
                }
            }
            
            return stats
        except Exception as e:
            logger.error(f"Error getting repository stats for {repo_name}: {e}")
            return {}
    
    def setup_webhook(self, repo_name: str, webhook_url: str, events: List[str] = None) -> bool:
        """Setup webhook for repository."""
        try:
            repo = self.get_repository(repo_name)
            if not repo:
                return False
            
            config = {
                'url': webhook_url,
                'content_type': 'json'
            }
            
            events = events or ['push', 'pull_request', 'issues']
            
            repo.create_hook('web', config, events, active=True)
            return True
        except Exception as e:
            logger.error(f"Error setting up webhook for {repo_name}: {e}")
            return False

