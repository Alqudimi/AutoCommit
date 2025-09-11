"""
Main Flask application for AutoCommit.
Developed by Alqudimi Technology - All rights reserved.
"""

import os
import logging
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from datetime import datetime

from config import config
from models import db, init_db, User, Repository, CommitTemplate, AutomationRule, Report, Log
from services.commit_generation_service import CommitGenerationService
from services.issue_pr_service import IssuePRService
from services.report_service import ReportService
from integrations.github_api import GitHubAPI
from integrations.slack_api import SlackAPI

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_app(config_name=None):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    
    # Load configuration
    config_name = config_name or os.environ.get('FLASK_ENV', 'development')
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    CORS(app, origins="*")  # Allow all origins for development
    
    # Initialize database
    init_db(app)
    
    # Initialize services
    commit_service = CommitGenerationService()
    issue_pr_service = IssuePRService()
    report_service = ReportService()
    
    @app.route('/')
    def index():
        """Root endpoint."""
        return jsonify({
            'message': 'AutoCommit API - Developed by Alqudimi Technology',
            'version': '1.0.0',
            'status': 'running'
        })
    
    @app.route('/api/v1/health')
    def health_check():
        """Health check endpoint."""
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'services': {
                'database': 'connected',
                'github_api': 'available',
                'openai_api': 'available'
            }
        })
    
    # Commit Message Generation Endpoints
    @app.route('/api/v1/commit-messages/generate', methods=['POST'])
    def generate_commit_messages():
        """Generate commit message suggestions."""
        try:
            data = request.get_json()
            
            if not data or 'diff' not in data or 'files' not in data:
                return jsonify({'error': 'Missing required fields: diff, files'}), 400
            
            diff_content = data['diff']
            file_paths = data['files']
            template_type = data.get('template_type', 'conventional')
            count = data.get('count', 3)
            
            messages = commit_service.generate_commit_messages(
                diff_content, file_paths, template_type, count
            )
            
            return jsonify({
                'success': True,
                'messages': messages,
                'template_type': template_type
            })
        
        except Exception as e:
            logger.error(f"Error generating commit messages: {e}")
            return jsonify({'error': str(e)}), 500
    
    # GitHub Webhook Endpoint
    @app.route('/api/v1/webhooks/github', methods=['POST'])
    def github_webhook():
        """Handle GitHub webhook events."""
        try:
            event_type = request.headers.get('X-GitHub-Event')
            payload = request.get_json()
            
            if not event_type or not payload:
                return jsonify({'error': 'Invalid webhook payload'}), 400
            
            # Process the webhook event
            result = issue_pr_service.process_webhook_event(event_type, payload)
            
            # Log the webhook event
            repo_name = payload.get('repository', {}).get('full_name', 'unknown')
            log = Log(
                action_type=f'webhook_{event_type}',
                description=f'Processed {event_type} webhook for {repo_name}',
                metadata={'event_type': event_type, 'result': result}
            )
            db.session.add(log)
            db.session.commit()
            
            return jsonify(result)
        
        except Exception as e:
            logger.error(f"Error processing GitHub webhook: {e}")
            return jsonify({'error': str(e)}), 500
    
    # Repository Management Endpoints
    @app.route('/api/v1/repositories', methods=['GET'])
    def get_repositories():
        """Get all repositories."""
        try:
            repositories = Repository.query.all()
            return jsonify({
                'repositories': [
                    {
                        'id': repo.id,
                        'name': repo.name,
                        'full_name': repo.full_name,
                        'autocommit_enabled': repo.autocommit_enabled,
                        'auto_issue_management': repo.auto_issue_management,
                        'auto_pr_management': repo.auto_pr_management,
                        'weekly_reports': repo.weekly_reports,
                        'created_at': repo.created_at.isoformat()
                    }
                    for repo in repositories
                ]
            })
        
        except Exception as e:
            logger.error(f"Error getting repositories: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/v1/repositories', methods=['POST'])
    def add_repository():
        """Add a new repository."""
        try:
            data = request.get_json()
            
            if not data or 'full_name' not in data or 'github_repo_id' not in data:
                return jsonify({'error': 'Missing required fields'}), 400
            
            # Check if repository already exists
            existing_repo = Repository.query.filter_by(
                github_repo_id=data['github_repo_id']
            ).first()
            
            if existing_repo:
                return jsonify({'error': 'Repository already exists'}), 409
            
            # Create new repository
            repo = Repository(
                github_repo_id=data['github_repo_id'],
                name=data.get('name', data['full_name'].split('/')[-1]),
                full_name=data['full_name'],
                user_id=data.get('user_id', 1),  # Default user for now
                autocommit_enabled=data.get('autocommit_enabled', True),
                auto_issue_management=data.get('auto_issue_management', True),
                auto_pr_management=data.get('auto_pr_management', True),
                weekly_reports=data.get('weekly_reports', True)
            )
            
            db.session.add(repo)
            db.session.commit()
            
            return jsonify({
                'success': True,
                'repository': {
                    'id': repo.id,
                    'name': repo.name,
                    'full_name': repo.full_name
                }
            }), 201
        
        except Exception as e:
            logger.error(f"Error adding repository: {e}")
            return jsonify({'error': str(e)}), 500
    
    # Report Endpoints
    @app.route('/api/v1/reports/generate', methods=['POST'])
    def generate_report():
        """Generate a performance report."""
        try:
            data = request.get_json()
            
            if not data or 'repo_name' not in data:
                return jsonify({'error': 'Missing repo_name'}), 400
            
            repo_name = data['repo_name']
            weeks = data.get('weeks', 1)
            
            result = report_service.generate_weekly_report(repo_name, weeks)
            
            if result:
                return jsonify(result)
            else:
                return jsonify({'error': 'Failed to generate report'}), 500
        
        except Exception as e:
            logger.error(f"Error generating report: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/v1/reports/<int:repo_id>')
    def get_reports(repo_id):
        """Get report history for a repository."""
        try:
            reports = report_service.get_report_history(repo_id)
            return jsonify({'reports': reports})
        
        except Exception as e:
            logger.error(f"Error getting reports: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/v1/reports/download/<int:report_id>')
    def download_report(report_id):
        """Download a specific report."""
        try:
            report = Report.query.get_or_404(report_id)
            
            if not report.file_path or not os.path.exists(report.file_path):
                return jsonify({'error': 'Report file not found'}), 404
            
            return send_file(
                report.file_path,
                as_attachment=True,
                download_name=f"report_{report.id}.pdf"
            )
        
        except Exception as e:
            logger.error(f"Error downloading report: {e}")
            return jsonify({'error': str(e)}), 500
    
    # Automation Rules Endpoints
    @app.route('/api/v1/automation-rules/<int:repo_id>')
    def get_automation_rules(repo_id):
        """Get automation rules for a repository."""
        try:
            rules = issue_pr_service.get_automation_rules(repo_id)
            return jsonify({'rules': rules})
        
        except Exception as e:
            logger.error(f"Error getting automation rules: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/v1/automation-rules', methods=['POST'])
    def create_automation_rule():
        """Create a new automation rule."""
        try:
            data = request.get_json()
            
            required_fields = ['repo_id', 'rule_type', 'conditions', 'actions']
            if not data or not all(field in data for field in required_fields):
                return jsonify({'error': 'Missing required fields'}), 400
            
            success = issue_pr_service.create_automation_rule(
                data['repo_id'],
                data['rule_type'],
                data['conditions'],
                data['actions']
            )
            
            if success:
                return jsonify({'success': True}), 201
            else:
                return jsonify({'error': 'Failed to create rule'}), 500
        
        except Exception as e:
            logger.error(f"Error creating automation rule: {e}")
            return jsonify({'error': str(e)}), 500
    
    # Settings Endpoints
    @app.route('/api/v1/settings/repository/<int:repo_id>', methods=['GET', 'PUT'])
    def repository_settings(repo_id):
        """Get or update repository settings."""
        try:
            repo = Repository.query.get_or_404(repo_id)
            
            if request.method == 'GET':
                return jsonify({
                    'id': repo.id,
                    'name': repo.name,
                    'full_name': repo.full_name,
                    'autocommit_enabled': repo.autocommit_enabled,
                    'auto_issue_management': repo.auto_issue_management,
                    'auto_pr_management': repo.auto_pr_management,
                    'weekly_reports': repo.weekly_reports,
                    'settings': repo.get_settings()
                })
            
            elif request.method == 'PUT':
                data = request.get_json()
                
                # Update basic settings
                if 'autocommit_enabled' in data:
                    repo.autocommit_enabled = data['autocommit_enabled']
                if 'auto_issue_management' in data:
                    repo.auto_issue_management = data['auto_issue_management']
                if 'auto_pr_management' in data:
                    repo.auto_pr_management = data['auto_pr_management']
                if 'weekly_reports' in data:
                    repo.weekly_reports = data['weekly_reports']
                
                # Update additional settings
                if 'settings' in data:
                    repo.set_settings(data['settings'])
                
                db.session.commit()
                
                return jsonify({'success': True})
        
        except Exception as e:
            logger.error(f"Error handling repository settings: {e}")
            return jsonify({'error': str(e)}), 500
    
    # Commit Templates Endpoints
    @app.route('/api/v1/commit-templates')
    def get_commit_templates():
        """Get all commit templates."""
        try:
            templates = CommitTemplate.query.all()
            return jsonify({
                'templates': [
                    {
                        'id': template.id,
                        'name': template.name,
                        'template': template.template,
                        'commit_type': template.commit_type,
                        'description': template.description,
                        'is_default': template.is_default
                    }
                    for template in templates
                ]
            })
        
        except Exception as e:
            logger.error(f"Error getting commit templates: {e}")
            return jsonify({'error': str(e)}), 500
    
    # Logs Endpoint
    @app.route('/api/v1/logs')
    def get_logs():
        """Get system logs."""
        try:
            limit = request.args.get('limit', 50, type=int)
            repo_id = request.args.get('repo_id', type=int)
            
            query = Log.query
            if repo_id:
                query = query.filter_by(repository_id=repo_id)
            
            logs = query.order_by(Log.created_at.desc()).limit(limit).all()
            
            return jsonify({
                'logs': [
                    {
                        'id': log.id,
                        'action_type': log.action_type,
                        'description': log.description,
                        'status': log.status,
                        'created_at': log.created_at.isoformat(),
                        'metadata': log.get_metadata()
                    }
                    for log in logs
                ]
            })
        
        except Exception as e:
            logger.error(f"Error getting logs: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return jsonify({'error': 'Endpoint not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        return jsonify({'error': 'Internal server error'}), 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    
    # Get configuration from environment
    host = os.environ.get('APP_HOST', '0.0.0.0')
    port = int(os.environ.get('APP_PORT', 5000))
    debug = os.environ.get('DEBUG', 'True').lower() == 'true'
    
    logger.info(f"Starting AutoCommit API server on {host}:{port}")
    app.run(host=host, port=port, debug=debug)

