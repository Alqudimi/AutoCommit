"""
Report generation service for AutoCommit application.
Developed by Alqudimi Technology - All rights reserved.
"""

import os
import json
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import matplotlib.pyplot as plt
import pandas as pd
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import io
import base64

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from integrations.github_api import GitHubAPI
from models import db, Repository, Report

logger = logging.getLogger(__name__)

class ReportService:
    """Service for generating performance reports."""
    
    def __init__(self, github_token: str = None):
        """Initialize the report service."""
        self.github_api = GitHubAPI(github_token)
        self.reports_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'reports')
        os.makedirs(self.reports_dir, exist_ok=True)
    
    def generate_weekly_report(self, repo_name: str, weeks: int = 1) -> Optional[Dict]:
        """Generate a weekly performance report for a repository."""
        try:
            end_date = datetime.now()
            start_date = end_date - timedelta(weeks=weeks)
            
            # Collect data
            metrics = self._collect_repository_metrics(repo_name, start_date, end_date)
            
            if not metrics:
                logger.warning(f"No data collected for repository {repo_name}")
                return None
            
            # Generate visualizations
            charts = self._generate_charts(metrics, repo_name)
            
            # Create report document
            report_path = self._create_pdf_report(repo_name, metrics, charts, start_date, end_date)
            
            # Save report to database
            repo = Repository.query.filter_by(full_name=repo_name).first()
            if repo:
                report_record = Report(
                    repository_id=repo.id,
                    report_type='weekly',
                    start_date=start_date,
                    end_date=end_date,
                    file_path=report_path
                )
                report_record.set_metrics_data(metrics)
                
                db.session.add(report_record)
                db.session.commit()
            
            return {
                'success': True,
                'report_path': report_path,
                'metrics': metrics,
                'period': f"{start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}"
            }
        
        except Exception as e:
            logger.error(f"Error generating weekly report for {repo_name}: {e}")
            return None
    
    def _collect_repository_metrics(self, repo_name: str, start_date: datetime, end_date: datetime) -> Dict[str, Any]:
        """Collect repository metrics for the specified period."""
        try:
            # Get commits
            commits = self.github_api.get_commits(repo_name, since=start_date, until=end_date)
            
            # Get issues
            issues = self.github_api.get_issues(repo_name, since=start_date)
            issues_in_period = [i for i in issues if start_date <= i['created_at'] <= end_date]
            
            # Get pull requests
            prs = self.github_api.get_pull_requests(repo_name, since=start_date)
            prs_in_period = [pr for pr in prs if start_date <= pr['created_at'] <= end_date]
            
            # Calculate metrics
            metrics = {
                'period': {
                    'start': start_date.isoformat(),
                    'end': end_date.isoformat(),
                    'days': (end_date - start_date).days
                },
                'commits': self._analyze_commits(commits),
                'issues': self._analyze_issues(issues_in_period),
                'pull_requests': self._analyze_pull_requests(prs_in_period),
                'contributors': self._analyze_contributors(commits),
                'activity': self._analyze_daily_activity(commits, issues_in_period, prs_in_period)
            }
            
            return metrics
        
        except Exception as e:
            logger.error(f"Error collecting metrics for {repo_name}: {e}")
            return {}
    
    def _analyze_commits(self, commits: List[Dict]) -> Dict[str, Any]:
        """Analyze commit data."""
        if not commits:
            return {'total': 0, 'authors': 0, 'additions': 0, 'deletions': 0, 'files_changed': 0}
        
        authors = set(commit['author'] for commit in commits)
        total_additions = sum(commit['stats']['additions'] for commit in commits)
        total_deletions = sum(commit['stats']['deletions'] for commit in commits)
        
        # Analyze commit messages
        commit_types = {}
        for commit in commits:
            message = commit['message'].lower()
            if message.startswith('feat'):
                commit_types['feat'] = commit_types.get('feat', 0) + 1
            elif message.startswith('fix'):
                commit_types['fix'] = commit_types.get('fix', 0) + 1
            elif message.startswith('docs'):
                commit_types['docs'] = commit_types.get('docs', 0) + 1
            else:
                commit_types['other'] = commit_types.get('other', 0) + 1
        
        return {
            'total': len(commits),
            'authors': len(authors),
            'additions': total_additions,
            'deletions': total_deletions,
            'net_changes': total_additions - total_deletions,
            'commit_types': commit_types,
            'avg_per_day': len(commits) / 7 if commits else 0
        }
    
    def _analyze_issues(self, issues: List[Dict]) -> Dict[str, Any]:
        """Analyze issue data."""
        if not issues:
            return {'total': 0, 'open': 0, 'closed': 0, 'avg_close_time': 0}
        
        open_issues = [i for i in issues if i['state'] == 'open']
        closed_issues = [i for i in issues if i['state'] == 'closed']
        
        # Calculate average close time for closed issues
        close_times = []
        for issue in closed_issues:
            if issue['closed_at']:
                created = issue['created_at']
                closed = issue['closed_at']
                close_time = (closed - created).total_seconds() / 3600  # hours
                close_times.append(close_time)
        
        avg_close_time = sum(close_times) / len(close_times) if close_times else 0
        
        # Analyze labels
        all_labels = []
        for issue in issues:
            all_labels.extend(issue['labels'])
        
        label_counts = {}
        for label in all_labels:
            label_counts[label] = label_counts.get(label, 0) + 1
        
        return {
            'total': len(issues),
            'open': len(open_issues),
            'closed': len(closed_issues),
            'avg_close_time_hours': round(avg_close_time, 2),
            'top_labels': dict(sorted(label_counts.items(), key=lambda x: x[1], reverse=True)[:5])
        }
    
    def _analyze_pull_requests(self, prs: List[Dict]) -> Dict[str, Any]:
        """Analyze pull request data."""
        if not prs:
            return {'total': 0, 'open': 0, 'merged': 0, 'closed': 0, 'avg_merge_time': 0}
        
        open_prs = [pr for pr in prs if pr['state'] == 'open']
        merged_prs = [pr for pr in prs if pr['merged_at'] is not None]
        closed_prs = [pr for pr in prs if pr['state'] == 'closed' and pr['merged_at'] is None]
        
        # Calculate average merge time
        merge_times = []
        for pr in merged_prs:
            if pr['merged_at']:
                created = pr['created_at']
                merged = pr['merged_at']
                merge_time = (merged - created).total_seconds() / 3600  # hours
                merge_times.append(merge_time)
        
        avg_merge_time = sum(merge_times) / len(merge_times) if merge_times else 0
        
        return {
            'total': len(prs),
            'open': len(open_prs),
            'merged': len(merged_prs),
            'closed': len(closed_prs),
            'avg_merge_time_hours': round(avg_merge_time, 2),
            'merge_rate': len(merged_prs) / len(prs) if prs else 0
        }
    
    def _analyze_contributors(self, commits: List[Dict]) -> Dict[str, Any]:
        """Analyze contributor activity."""
        if not commits:
            return {'total': 0, 'top_contributors': {}}
        
        contributor_stats = {}
        for commit in commits:
            author = commit['author']
            if author not in contributor_stats:
                contributor_stats[author] = {
                    'commits': 0,
                    'additions': 0,
                    'deletions': 0
                }
            
            contributor_stats[author]['commits'] += 1
            contributor_stats[author]['additions'] += commit['stats']['additions']
            contributor_stats[author]['deletions'] += commit['stats']['deletions']
        
        # Sort by commit count
        top_contributors = dict(sorted(
            contributor_stats.items(),
            key=lambda x: x[1]['commits'],
            reverse=True
        )[:5])
        
        return {
            'total': len(contributor_stats),
            'top_contributors': top_contributors
        }
    
    def _analyze_daily_activity(self, commits: List[Dict], issues: List[Dict], prs: List[Dict]) -> Dict[str, List]:
        """Analyze daily activity patterns."""
        daily_activity = {}
        
        # Process commits
        for commit in commits:
            date = commit['date'].date()
            date_str = date.isoformat()
            if date_str not in daily_activity:
                daily_activity[date_str] = {'commits': 0, 'issues': 0, 'prs': 0}
            daily_activity[date_str]['commits'] += 1
        
        # Process issues
        for issue in issues:
            date = issue['created_at'].date()
            date_str = date.isoformat()
            if date_str not in daily_activity:
                daily_activity[date_str] = {'commits': 0, 'issues': 0, 'prs': 0}
            daily_activity[date_str]['issues'] += 1
        
        # Process PRs
        for pr in prs:
            date = pr['created_at'].date()
            date_str = date.isoformat()
            if date_str not in daily_activity:
                daily_activity[date_str] = {'commits': 0, 'issues': 0, 'prs': 0}
            daily_activity[date_str]['prs'] += 1
        
        return daily_activity
    
    def _generate_charts(self, metrics: Dict, repo_name: str) -> Dict[str, str]:
        """Generate charts for the report."""
        charts = {}
        
        try:
            # Commit activity chart
            if metrics['activity']:
                charts['activity'] = self._create_activity_chart(metrics['activity'], repo_name)
            
            # Commit types pie chart
            if metrics['commits']['commit_types']:
                charts['commit_types'] = self._create_commit_types_chart(metrics['commits']['commit_types'])
            
            # Contributors chart
            if metrics['contributors']['top_contributors']:
                charts['contributors'] = self._create_contributors_chart(metrics['contributors']['top_contributors'])
        
        except Exception as e:
            logger.error(f"Error generating charts: {e}")
        
        return charts
    
    def _create_activity_chart(self, activity_data: Dict, repo_name: str) -> str:
        """Create daily activity chart."""
        dates = sorted(activity_data.keys())
        commits = [activity_data[date]['commits'] for date in dates]
        issues = [activity_data[date]['issues'] for date in dates]
        prs = [activity_data[date]['prs'] for date in dates]
        
        plt.figure(figsize=(12, 6))
        plt.plot(dates, commits, label='Commits', marker='o')
        plt.plot(dates, issues, label='Issues', marker='s')
        plt.plot(dates, prs, label='Pull Requests', marker='^')
        
        plt.title(f'Daily Activity - {repo_name}')
        plt.xlabel('Date')
        plt.ylabel('Count')
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        # Save to base64 string
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
        buffer.seek(0)
        chart_data = base64.b64encode(buffer.getvalue()).decode()
        plt.close()
        
        return chart_data
    
    def _create_commit_types_chart(self, commit_types: Dict) -> str:
        """Create commit types pie chart."""
        labels = list(commit_types.keys())
        sizes = list(commit_types.values())
        
        plt.figure(figsize=(8, 8))
        plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
        plt.title('Commit Types Distribution')
        plt.axis('equal')
        
        # Save to base64 string
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
        buffer.seek(0)
        chart_data = base64.b64encode(buffer.getvalue()).decode()
        plt.close()
        
        return chart_data
    
    def _create_contributors_chart(self, contributors: Dict) -> str:
        """Create top contributors chart."""
        names = list(contributors.keys())
        commit_counts = [contributors[name]['commits'] for name in names]
        
        plt.figure(figsize=(10, 6))
        plt.bar(names, commit_counts)
        plt.title('Top Contributors by Commits')
        plt.xlabel('Contributors')
        plt.ylabel('Number of Commits')
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        # Save to base64 string
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
        buffer.seek(0)
        chart_data = base64.b64encode(buffer.getvalue()).decode()
        plt.close()
        
        return chart_data
    
    def _create_pdf_report(self, repo_name: str, metrics: Dict, charts: Dict, 
                          start_date: datetime, end_date: datetime) -> str:
        """Create PDF report."""
        filename = f"report_{repo_name.replace('/', '_')}_{start_date.strftime('%Y%m%d')}_{end_date.strftime('%Y%m%d')}.pdf"
        filepath = os.path.join(self.reports_dir, filename)
        
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=1  # Center
        )
        story.append(Paragraph(f"AutoCommit Weekly Report", title_style))
        story.append(Paragraph(f"Repository: {repo_name}", styles['Heading2']))
        story.append(Paragraph(f"Period: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}", styles['Normal']))
        story.append(Spacer(1, 20))
        
        # Executive Summary
        story.append(Paragraph("Executive Summary", styles['Heading2']))
        summary_data = [
            ['Metric', 'Value'],
            ['Total Commits', str(metrics['commits']['total'])],
            ['Active Contributors', str(metrics['contributors']['total'])],
            ['Issues Created', str(metrics['issues']['total'])],
            ['Pull Requests', str(metrics['pull_requests']['total'])],
            ['Lines Added', str(metrics['commits']['additions'])],
            ['Lines Deleted', str(metrics['commits']['deletions'])]
        ]
        
        summary_table = Table(summary_data)
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(summary_table)
        story.append(Spacer(1, 20))
        
        # Detailed Metrics
        story.append(Paragraph("Detailed Analysis", styles['Heading2']))
        
        # Commits section
        story.append(Paragraph("Commits", styles['Heading3']))
        story.append(Paragraph(f"Total commits: {metrics['commits']['total']}", styles['Normal']))
        story.append(Paragraph(f"Average commits per day: {metrics['commits']['avg_per_day']:.1f}", styles['Normal']))
        story.append(Paragraph(f"Net code changes: +{metrics['commits']['additions']} -{metrics['commits']['deletions']}", styles['Normal']))
        story.append(Spacer(1, 10))
        
        # Issues section
        story.append(Paragraph("Issues", styles['Heading3']))
        story.append(Paragraph(f"Total issues: {metrics['issues']['total']}", styles['Normal']))
        story.append(Paragraph(f"Open issues: {metrics['issues']['open']}", styles['Normal']))
        story.append(Paragraph(f"Closed issues: {metrics['issues']['closed']}", styles['Normal']))
        if metrics['issues']['avg_close_time_hours'] > 0:
            story.append(Paragraph(f"Average close time: {metrics['issues']['avg_close_time_hours']:.1f} hours", styles['Normal']))
        story.append(Spacer(1, 10))
        
        # Pull Requests section
        story.append(Paragraph("Pull Requests", styles['Heading3']))
        story.append(Paragraph(f"Total PRs: {metrics['pull_requests']['total']}", styles['Normal']))
        story.append(Paragraph(f"Merged PRs: {metrics['pull_requests']['merged']}", styles['Normal']))
        story.append(Paragraph(f"Merge rate: {metrics['pull_requests']['merge_rate']:.1%}", styles['Normal']))
        if metrics['pull_requests']['avg_merge_time_hours'] > 0:
            story.append(Paragraph(f"Average merge time: {metrics['pull_requests']['avg_merge_time_hours']:.1f} hours", styles['Normal']))
        story.append(Spacer(1, 20))
        
        # Footer
        story.append(Spacer(1, 50))
        footer_style = ParagraphStyle(
            'Footer',
            parent=styles['Normal'],
            fontSize=10,
            alignment=1,  # Center
            textColor=colors.grey
        )
        story.append(Paragraph("Generated by AutoCommit - Alqudimi Technology", footer_style))
        story.append(Paragraph(f"Report generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", footer_style))
        
        doc.build(story)
        return filepath
    
    def get_report_history(self, repo_id: int, limit: int = 10) -> List[Dict]:
        """Get report history for a repository."""
        try:
            reports = Report.query.filter_by(repository_id=repo_id)\
                                 .order_by(Report.created_at.desc())\
                                 .limit(limit).all()
            
            return [
                {
                    'id': report.id,
                    'report_type': report.report_type,
                    'start_date': report.start_date.isoformat(),
                    'end_date': report.end_date.isoformat(),
                    'created_at': report.created_at.isoformat(),
                    'file_path': report.file_path,
                    'metrics_summary': self._extract_metrics_summary(report.get_metrics_data())
                }
                for report in reports
            ]
        
        except Exception as e:
            logger.error(f"Error getting report history: {e}")
            return []
    
    def _extract_metrics_summary(self, metrics_data: Dict) -> Dict:
        """Extract key metrics for summary."""
        if not metrics_data:
            return {}
        
        return {
            'commits': metrics_data.get('commits', {}).get('total', 0),
            'issues': metrics_data.get('issues', {}).get('total', 0),
            'pull_requests': metrics_data.get('pull_requests', {}).get('total', 0),
            'contributors': metrics_data.get('contributors', {}).get('total', 0)
        }

