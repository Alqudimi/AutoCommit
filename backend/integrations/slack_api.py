"""
Slack API integration module for AutoCommit application.
Developed by Alqudimi Technology - All rights reserved.
"""

import os
import requests
import json
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

class SlackAPI:
    """Slack API wrapper for sending notifications."""
    
    def __init__(self, bot_token: str = None, webhook_url: str = None):
        """Initialize Slack API client."""
        self.bot_token = bot_token or os.environ.get('SLACK_BOT_TOKEN')
        self.webhook_url = webhook_url or os.environ.get('SLACK_WEBHOOK_URL')
        
        self.headers = {
            'Content-Type': 'application/json'
        }
        
        if self.bot_token:
            self.headers['Authorization'] = f'Bearer {self.bot_token}'
    
    def send_message(self, channel: str, text: str, blocks: List[Dict] = None) -> bool:
        """Send a message to a Slack channel."""
        try:
            if not self.bot_token:
                logger.warning("Slack bot token not configured")
                return False
            
            url = 'https://slack.com/api/chat.postMessage'
            
            payload = {
                'channel': channel,
                'text': text
            }
            
            if blocks:
                payload['blocks'] = blocks
            
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            
            result = response.json()
            return result.get('ok', False)
        
        except Exception as e:
            logger.error(f"Error sending Slack message: {e}")
            return False
    
    def send_webhook_message(self, text: str, blocks: List[Dict] = None) -> bool:
        """Send a message using webhook URL."""
        try:
            if not self.webhook_url:
                logger.warning("Slack webhook URL not configured")
                return False
            
            payload = {'text': text}
            
            if blocks:
                payload['blocks'] = blocks
            
            response = requests.post(self.webhook_url, json=payload)
            response.raise_for_status()
            
            return response.status_code == 200
        
        except Exception as e:
            logger.error(f"Error sending webhook message: {e}")
            return False
    
    def send_commit_notification(self, repo_name: str, commit_info: Dict, channel: str = None) -> bool:
        """Send a commit notification."""
        try:
            text = f"New commit in {repo_name}"
            
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": f"📝 New Commit in {repo_name}"
                    }
                },
                {
                    "type": "section",
                    "fields": [
                        {
                            "type": "mrkdwn",
                            "text": f"*Author:* {commit_info.get('author', 'Unknown')}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*SHA:* `{commit_info.get('sha', '')[:8]}`"
                        }
                    ]
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Message:* {commit_info.get('message', '')}"
                    }
                }
            ]
            
            if commit_info.get('url'):
                blocks.append({
                    "type": "actions",
                    "elements": [
                        {
                            "type": "button",
                            "text": {
                                "type": "plain_text",
                                "text": "View Commit"
                            },
                            "url": commit_info['url']
                        }
                    ]
                })
            
            if channel:
                return self.send_message(channel, text, blocks)
            else:
                return self.send_webhook_message(text, blocks)
        
        except Exception as e:
            logger.error(f"Error sending commit notification: {e}")
            return False
    
    def send_issue_notification(self, repo_name: str, issue_info: Dict, action: str, channel: str = None) -> bool:
        """Send an issue notification."""
        try:
            action_emoji = {
                'opened': '🆕',
                'closed': '✅',
                'reopened': '🔄'
            }.get(action, '📋')
            
            text = f"{action_emoji} Issue {action} in {repo_name}"
            
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": f"{action_emoji} Issue {action.title()} in {repo_name}"
                    }
                },
                {
                    "type": "section",
                    "fields": [
                        {
                            "type": "mrkdwn",
                            "text": f"*Issue:* #{issue_info.get('number', '')}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*Status:* {issue_info.get('state', '').title()}"
                        }
                    ]
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Title:* {issue_info.get('title', '')}"
                    }
                }
            ]
            
            if issue_info.get('assignees'):
                assignees = ', '.join(issue_info['assignees'])
                blocks.append({
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Assignees:* {assignees}"
                    }
                })
            
            if issue_info.get('url'):
                blocks.append({
                    "type": "actions",
                    "elements": [
                        {
                            "type": "button",
                            "text": {
                                "type": "plain_text",
                                "text": "View Issue"
                            },
                            "url": issue_info['url']
                        }
                    ]
                })
            
            if channel:
                return self.send_message(channel, text, blocks)
            else:
                return self.send_webhook_message(text, blocks)
        
        except Exception as e:
            logger.error(f"Error sending issue notification: {e}")
            return False
    
    def send_pr_notification(self, repo_name: str, pr_info: Dict, action: str, channel: str = None) -> bool:
        """Send a pull request notification."""
        try:
            action_emoji = {
                'opened': '🔀',
                'closed': '❌',
                'merged': '✅',
                'review_requested': '👀'
            }.get(action, '📋')
            
            text = f"{action_emoji} Pull Request {action} in {repo_name}"
            
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": f"{action_emoji} Pull Request {action.title()} in {repo_name}"
                    }
                },
                {
                    "type": "section",
                    "fields": [
                        {
                            "type": "mrkdwn",
                            "text": f"*PR:* #{pr_info.get('number', '')}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*Status:* {pr_info.get('state', '').title()}"
                        }
                    ]
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Title:* {pr_info.get('title', '')}"
                    }
                }
            ]
            
            if pr_info.get('head_branch') and pr_info.get('base_branch'):
                blocks.append({
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Branch:* `{pr_info['head_branch']}` → `{pr_info['base_branch']}`"
                    }
                })
            
            if pr_info.get('reviewers'):
                reviewers = ', '.join(pr_info['reviewers'])
                blocks.append({
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Reviewers:* {reviewers}"
                    }
                })
            
            if pr_info.get('url'):
                blocks.append({
                    "type": "actions",
                    "elements": [
                        {
                            "type": "button",
                            "text": {
                                "type": "plain_text",
                                "text": "View Pull Request"
                            },
                            "url": pr_info['url']
                        }
                    ]
                })
            
            if channel:
                return self.send_message(channel, text, blocks)
            else:
                return self.send_webhook_message(text, blocks)
        
        except Exception as e:
            logger.error(f"Error sending PR notification: {e}")
            return False
    
    def send_report_notification(self, repo_name: str, report_info: Dict, channel: str = None) -> bool:
        """Send a report notification."""
        try:
            text = f"📊 Weekly Report for {repo_name}"
            
            metrics = report_info.get('metrics', {})
            
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": f"📊 Weekly Report for {repo_name}"
                    }
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Period:* {report_info.get('period', '')}"
                    }
                },
                {
                    "type": "section",
                    "fields": [
                        {
                            "type": "mrkdwn",
                            "text": f"*Commits:* {metrics.get('commits', {}).get('total', 0)}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*Issues:* {metrics.get('issues', {}).get('total', 0)}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*Pull Requests:* {metrics.get('pull_requests', {}).get('total', 0)}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*Contributors:* {metrics.get('contributors', {}).get('total', 0)}"
                        }
                    ]
                }
            ]
            
            if report_info.get('report_url'):
                blocks.append({
                    "type": "actions",
                    "elements": [
                        {
                            "type": "button",
                            "text": {
                                "type": "plain_text",
                                "text": "Download Report"
                            },
                            "url": report_info['report_url']
                        }
                    ]
                })
            
            if channel:
                return self.send_message(channel, text, blocks)
            else:
                return self.send_webhook_message(text, blocks)
        
        except Exception as e:
            logger.error(f"Error sending report notification: {e}")
            return False
    
    def send_automation_notification(self, repo_name: str, action: str, details: str, channel: str = None) -> bool:
        """Send an automation action notification."""
        try:
            text = f"🤖 AutoCommit Action in {repo_name}"
            
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": f"🤖 AutoCommit Action in {repo_name}"
                    }
                },
                {
                    "type": "section",
                    "fields": [
                        {
                            "type": "mrkdwn",
                            "text": f"*Action:* {action}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*Repository:* {repo_name}"
                        }
                    ]
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Details:* {details}"
                    }
                }
            ]
            
            if channel:
                return self.send_message(channel, text, blocks)
            else:
                return self.send_webhook_message(text, blocks)
        
        except Exception as e:
            logger.error(f"Error sending automation notification: {e}")
            return False

