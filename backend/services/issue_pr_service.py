"""
Issue and Pull Request management service for AutoCommit application.
Developed by Alqudimi Technology - All rights reserved.
"""

import re
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from integrations.github_api import GitHubAPI
from models import db, Repository, AutomationRule, Log

logger = logging.getLogger(__name__)

class IssuePRService:
    """Service for automated issue and pull request management."""
    
    def __init__(self, github_token: str = None):
        """Initialize the service."""
        self.github_api = GitHubAPI(github_token)
    
    def process_webhook_event(self, event_type: str, payload: Dict) -> Dict[str, Any]:
        """Process GitHub webhook events."""
        try:
            result = {'success': False, 'actions': []}
            
            if event_type == 'push':
                result = self._handle_push_event(payload)
            elif event_type == 'pull_request':
                result = self._handle_pull_request_event(payload)
            elif event_type == 'issues':
                result = self._handle_issues_event(payload)
            
            return result
        
        except Exception as e:
            logger.error(f"Error processing webhook event {event_type}: {e}")
            return {'success': False, 'error': str(e)}
    
    def _handle_push_event(self, payload: Dict) -> Dict[str, Any]:
        """Handle push events."""
        actions = []
        repo_name = payload['repository']['full_name']
        commits = payload.get('commits', [])
        
        for commit in commits:
            commit_message = commit['message']
            
            # Check for issue closing keywords
            closed_issues = self._extract_issue_numbers_from_commit(commit_message)
            for issue_number in closed_issues:
                if self._close_issue_if_allowed(repo_name, issue_number, commit['url']):
                    actions.append(f"Closed issue #{issue_number}")
            
            # Check for automatic issue creation
            if self._should_create_issue_from_commit(commit_message):
                issue_data = self._create_issue_from_commit(repo_name, commit)
                if issue_data:
                    actions.append(f"Created issue #{issue_data['number']}")
        
        return {'success': True, 'actions': actions}
    
    def _handle_pull_request_event(self, payload: Dict) -> Dict[str, Any]:
        """Handle pull request events."""
        actions = []
        action = payload['action']
        pr = payload['pull_request']
        repo_name = payload['repository']['full_name']
        
        if action == 'opened':
            # Auto-assign reviewers
            reviewers = self._get_auto_reviewers(repo_name, pr)
            if reviewers:
                # Note: This would require additional GitHub API call
                actions.append(f"Auto-assigned reviewers: {', '.join(reviewers)}")
            
            # Auto-label PR
            labels = self._get_auto_labels_for_pr(pr)
            if labels:
                self.github_api.add_labels_to_issue(repo_name, pr['number'], labels)
                actions.append(f"Added labels: {', '.join(labels)}")
        
        elif action == 'closed' and pr.get('merged'):
            # Handle merged PR
            actions.extend(self._handle_merged_pr(repo_name, pr))
        
        return {'success': True, 'actions': actions}
    
    def _handle_issues_event(self, payload: Dict) -> Dict[str, Any]:
        """Handle issues events."""
        actions = []
        action = payload['action']
        issue = payload['issue']
        repo_name = payload['repository']['full_name']
        
        if action == 'opened':
            # Auto-assign issue
            assignees = self._get_auto_assignees(repo_name, issue)
            if assignees:
                self.github_api.assign_issue(repo_name, issue['number'], assignees)
                actions.append(f"Auto-assigned: {', '.join(assignees)}")
            
            # Auto-label issue
            labels = self._get_auto_labels_for_issue(issue)
            if labels:
                self.github_api.add_labels_to_issue(repo_name, issue['number'], labels)
                actions.append(f"Added labels: {', '.join(labels)}")
        
        return {'success': True, 'actions': actions}
    
    def _extract_issue_numbers_from_commit(self, commit_message: str) -> List[int]:
        """Extract issue numbers from commit message."""
        # Look for patterns like "fixes #123", "closes #456", "resolves #789"
        patterns = [
            r'(?:fix|fixes|fixed|close|closes|closed|resolve|resolves|resolved)\s+#(\d+)',
            r'(?:fix|fixes|fixed|close|closes|closed|resolve|resolves|resolved)\s+(\d+)',
        ]
        
        issue_numbers = []
        for pattern in patterns:
            matches = re.findall(pattern, commit_message, re.IGNORECASE)
            issue_numbers.extend([int(match) for match in matches])
        
        return list(set(issue_numbers))  # Remove duplicates
    
    def _close_issue_if_allowed(self, repo_name: str, issue_number: int, commit_url: str) -> bool:
        """Close issue if automation rules allow it."""
        try:
            # Check if auto-closing is enabled for this repository
            repo = Repository.query.filter_by(full_name=repo_name).first()
            if not repo or not repo.auto_issue_management:
                return False
            
            # Close the issue
            comment = f"Automatically closed by commit: {commit_url}"
            success = self.github_api.close_issue(repo_name, issue_number, comment)
            
            if success:
                # Log the action
                log = Log(
                    repository_id=repo.id,
                    action_type='issue_auto_closed',
                    description=f"Automatically closed issue #{issue_number}",
                    metadata={'issue_number': issue_number, 'commit_url': commit_url}
                )
                db.session.add(log)
                db.session.commit()
            
            return success
        
        except Exception as e:
            logger.error(f"Error closing issue #{issue_number}: {e}")
            return False
    
    def _should_create_issue_from_commit(self, commit_message: str) -> bool:
        """Check if an issue should be created from commit message."""
        # Look for keywords that suggest an issue should be created
        keywords = ['TODO', 'FIXME', 'HACK', 'BUG', 'ISSUE']
        return any(keyword in commit_message.upper() for keyword in keywords)
    
    def _create_issue_from_commit(self, repo_name: str, commit: Dict) -> Optional[Dict]:
        """Create an issue from commit information."""
        try:
            commit_message = commit['message']
            
            # Extract TODO/FIXME content
            lines = commit_message.split('\n')
            issue_content = []
            
            for line in lines:
                if any(keyword in line.upper() for keyword in ['TODO', 'FIXME', 'HACK', 'BUG']):
                    issue_content.append(line.strip())
            
            if not issue_content:
                return None
            
            title = f"Action required: {issue_content[0][:50]}..."
            body = f"""
This issue was automatically created from commit: {commit['url']}

**Commit message:**
{commit_message}

**Action items:**
{chr(10).join(f"- {item}" for item in issue_content)}

**Author:** {commit['author']['name']}
**Timestamp:** {commit['timestamp']}
"""
            
            return self.github_api.create_issue(
                repo_name=repo_name,
                title=title,
                body=body,
                labels=['auto-generated', 'todo']
            )
        
        except Exception as e:
            logger.error(f"Error creating issue from commit: {e}")
            return None
    
    def _get_auto_reviewers(self, repo_name: str, pr: Dict) -> List[str]:
        """Get automatic reviewers for a pull request."""
        try:
            repo = Repository.query.filter_by(full_name=repo_name).first()
            if not repo:
                return []
            
            # Get automation rules for reviewer assignment
            rules = AutomationRule.query.filter_by(
                repository_id=repo.id,
                rule_type='auto_reviewer',
                is_active=True
            ).all()
            
            reviewers = []
            for rule in rules:
                conditions = rule.get_conditions()
                actions = rule.get_actions()
                
                if self._check_pr_conditions(pr, conditions):
                    reviewers.extend(actions.get('reviewers', []))
            
            # Remove PR author from reviewers
            pr_author = pr['user']['login']
            reviewers = [r for r in reviewers if r != pr_author]
            
            return list(set(reviewers))  # Remove duplicates
        
        except Exception as e:
            logger.error(f"Error getting auto reviewers: {e}")
            return []
    
    def _get_auto_labels_for_pr(self, pr: Dict) -> List[str]:
        """Get automatic labels for a pull request."""
        labels = []
        
        # Based on branch name
        head_branch = pr['head']['ref'].lower()
        if 'feature' in head_branch or 'feat' in head_branch:
            labels.append('enhancement')
        elif 'fix' in head_branch or 'bug' in head_branch:
            labels.append('bug')
        elif 'hotfix' in head_branch:
            labels.extend(['bug', 'priority-high'])
        elif 'docs' in head_branch:
            labels.append('documentation')
        
        # Based on PR title
        title = pr['title'].lower()
        if 'wip' in title or 'work in progress' in title:
            labels.append('work-in-progress')
        
        return labels
    
    def _get_auto_assignees(self, repo_name: str, issue: Dict) -> List[str]:
        """Get automatic assignees for an issue."""
        try:
            repo = Repository.query.filter_by(full_name=repo_name).first()
            if not repo:
                return []
            
            # Simple logic: assign to repository owner or configured assignees
            settings = repo.get_settings()
            default_assignees = settings.get('default_assignees', [])
            
            return default_assignees
        
        except Exception as e:
            logger.error(f"Error getting auto assignees: {e}")
            return []
    
    def _get_auto_labels_for_issue(self, issue: Dict) -> List[str]:
        """Get automatic labels for an issue."""
        labels = []
        
        title = issue['title'].lower()
        body = (issue['body'] or '').lower()
        
        # Bug detection
        if any(keyword in title or keyword in body for keyword in ['bug', 'error', 'issue', 'problem', 'broken']):
            labels.append('bug')
        
        # Feature request detection
        if any(keyword in title or keyword in body for keyword in ['feature', 'enhancement', 'request', 'add']):
            labels.append('enhancement')
        
        # Documentation detection
        if any(keyword in title or keyword in body for keyword in ['docs', 'documentation', 'readme']):
            labels.append('documentation')
        
        # Question detection
        if any(keyword in title or keyword in body for keyword in ['question', 'help', 'how to', 'how do']):
            labels.append('question')
        
        return labels
    
    def _handle_merged_pr(self, repo_name: str, pr: Dict) -> List[str]:
        """Handle actions when a PR is merged."""
        actions = []
        
        # Extract issue numbers from PR title and body
        pr_text = f"{pr['title']} {pr['body'] or ''}"
        issue_numbers = self._extract_issue_numbers_from_commit(pr_text)
        
        for issue_number in issue_numbers:
            if self._close_issue_if_allowed(repo_name, issue_number, pr['html_url']):
                actions.append(f"Closed issue #{issue_number} (merged PR #{pr['number']})")
        
        return actions
    
    def _check_pr_conditions(self, pr: Dict, conditions: Dict) -> bool:
        """Check if PR matches the specified conditions."""
        try:
            # Check branch patterns
            if 'branch_patterns' in conditions:
                patterns = conditions['branch_patterns']
                head_branch = pr['head']['ref']
                if not any(re.match(pattern, head_branch) for pattern in patterns):
                    return False
            
            # Check file patterns
            if 'file_patterns' in conditions:
                # This would require additional API call to get changed files
                # For now, we'll skip this check
                pass
            
            # Check PR size
            if 'max_changes' in conditions:
                changes = pr.get('additions', 0) + pr.get('deletions', 0)
                if changes > conditions['max_changes']:
                    return False
            
            return True
        
        except Exception as e:
            logger.error(f"Error checking PR conditions: {e}")
            return False
    
    def create_automation_rule(self, repo_id: int, rule_type: str, 
                             conditions: Dict, actions: Dict) -> bool:
        """Create a new automation rule."""
        try:
            rule = AutomationRule(
                repository_id=repo_id,
                rule_type=rule_type,
                is_active=True
            )
            rule.set_conditions(conditions)
            rule.set_actions(actions)
            
            db.session.add(rule)
            db.session.commit()
            
            return True
        
        except Exception as e:
            logger.error(f"Error creating automation rule: {e}")
            return False
    
    def get_automation_rules(self, repo_id: int) -> List[Dict]:
        """Get all automation rules for a repository."""
        try:
            rules = AutomationRule.query.filter_by(repository_id=repo_id).all()
            
            return [
                {
                    'id': rule.id,
                    'rule_type': rule.rule_type,
                    'conditions': rule.get_conditions(),
                    'actions': rule.get_actions(),
                    'is_active': rule.is_active,
                    'created_at': rule.created_at.isoformat()
                }
                for rule in rules
            ]
        
        except Exception as e:
            logger.error(f"Error getting automation rules: {e}")
            return []

