"""
Database models for AutoCommit application.
Developed by Alqudimi Technology - All rights reserved.
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class User(db.Model):
    """User model for storing user information and settings."""
    
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    github_username = db.Column(db.String(100), unique=True, nullable=False)
    github_token = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(120), nullable=True)
    slack_user_id = db.Column(db.String(50), nullable=True)
    notification_preferences = db.Column(db.Text, nullable=True)  # JSON string
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    repositories = db.relationship('Repository', backref='user', lazy=True)
    
    def __repr__(self):
        return f'<User {self.github_username}>'
    
    def get_notification_preferences(self):
        """Get notification preferences as dictionary."""
        if self.notification_preferences:
            return json.loads(self.notification_preferences)
        return {}
    
    def set_notification_preferences(self, preferences):
        """Set notification preferences from dictionary."""
        self.notification_preferences = json.dumps(preferences)

class Repository(db.Model):
    """Repository model for storing repository information and settings."""
    
    __tablename__ = 'repositories'
    
    id = db.Column(db.Integer, primary_key=True)
    github_repo_id = db.Column(db.Integer, unique=True, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    full_name = db.Column(db.String(300), nullable=False)  # owner/repo
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    autocommit_enabled = db.Column(db.Boolean, default=True)
    auto_issue_management = db.Column(db.Boolean, default=True)
    auto_pr_management = db.Column(db.Boolean, default=True)
    weekly_reports = db.Column(db.Boolean, default=True)
    commit_template_id = db.Column(db.Integer, db.ForeignKey('commit_templates.id'), nullable=True)
    settings = db.Column(db.Text, nullable=True)  # JSON string for additional settings
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    automation_rules = db.relationship('AutomationRule', backref='repository', lazy=True)
    reports = db.relationship('Report', backref='repository', lazy=True)
    logs = db.relationship('Log', backref='repository', lazy=True)
    
    def __repr__(self):
        return f'<Repository {self.full_name}>'
    
    def get_settings(self):
        """Get repository settings as dictionary."""
        if self.settings:
            return json.loads(self.settings)
        return {}
    
    def set_settings(self, settings):
        """Set repository settings from dictionary."""
        self.settings = json.dumps(settings)

class CommitTemplate(db.Model):
    """Commit template model for storing custom commit message templates."""
    
    __tablename__ = 'commit_templates'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    template = db.Column(db.Text, nullable=False)
    commit_type = db.Column(db.String(50), nullable=True)  # feat, fix, docs, etc.
    description = db.Column(db.Text, nullable=True)
    is_default = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    repositories = db.relationship('Repository', backref='commit_template', lazy=True)
    
    def __repr__(self):
        return f'<CommitTemplate {self.name}>'

class AutomationRule(db.Model):
    """Automation rule model for storing automation rules for issues and PRs."""
    
    __tablename__ = 'automation_rules'
    
    id = db.Column(db.Integer, primary_key=True)
    repository_id = db.Column(db.Integer, db.ForeignKey('repositories.id'), nullable=False)
    rule_type = db.Column(db.String(50), nullable=False)  # issue_auto_close, pr_auto_merge, etc.
    conditions = db.Column(db.Text, nullable=False)  # JSON string
    actions = db.Column(db.Text, nullable=False)  # JSON string
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<AutomationRule {self.rule_type}>'
    
    def get_conditions(self):
        """Get conditions as dictionary."""
        return json.loads(self.conditions)
    
    def set_conditions(self, conditions):
        """Set conditions from dictionary."""
        self.conditions = json.dumps(conditions)
    
    def get_actions(self):
        """Get actions as dictionary."""
        return json.loads(self.actions)
    
    def set_actions(self, actions):
        """Set actions from dictionary."""
        self.actions = json.dumps(actions)

class Report(db.Model):
    """Report model for storing generated performance reports."""
    
    __tablename__ = 'reports'
    
    id = db.Column(db.Integer, primary_key=True)
    repository_id = db.Column(db.Integer, db.ForeignKey('repositories.id'), nullable=False)
    report_type = db.Column(db.String(50), nullable=False)  # weekly, monthly, etc.
    start_date = db.Column(db.DateTime, nullable=False)
    end_date = db.Column(db.DateTime, nullable=False)
    metrics_data = db.Column(db.Text, nullable=False)  # JSON string
    file_path = db.Column(db.String(500), nullable=True)  # Path to generated report file
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Report {self.report_type} for {self.repository.name}>'
    
    def get_metrics_data(self):
        """Get metrics data as dictionary."""
        return json.loads(self.metrics_data)
    
    def set_metrics_data(self, data):
        """Set metrics data from dictionary."""
        self.metrics_data = json.dumps(data)

class Log(db.Model):
    """Log model for storing automation actions and system logs."""
    
    __tablename__ = 'logs'
    
    id = db.Column(db.Integer, primary_key=True)
    repository_id = db.Column(db.Integer, db.ForeignKey('repositories.id'), nullable=True)
    action_type = db.Column(db.String(100), nullable=False)  # commit_generated, issue_closed, etc.
    description = db.Column(db.Text, nullable=False)
    log_metadata = db.Column(db.Text, nullable=True)  # JSON string for additional data
    status = db.Column(db.String(20), nullable=False, default='success')  # success, error, warning
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Log {self.action_type}: {self.status}>'
    
    def get_metadata(self):
        """Get metadata as dictionary."""
        if self.metadata:
            return json.loads(self.metadata)
        return {}
    
    def set_metadata(self, data):
        """Set metadata from dictionary."""
        self.metadata = json.dumps(data)

def init_db(app):
    """Initialize database with the Flask app."""
    db.init_app(app)
    
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Create default commit templates if they don't exist
        if not CommitTemplate.query.filter_by(is_default=True).first():
            default_templates = [
                {
                    'name': 'Conventional Commits',
                    'template': '{type}({scope}): {description}',
                    'commit_type': 'conventional',
                    'description': 'Standard conventional commits format',
                    'is_default': True
                },
                {
                    'name': 'Simple',
                    'template': '{description}',
                    'commit_type': 'simple',
                    'description': 'Simple commit message format',
                    'is_default': False
                }
            ]
            
            for template_data in default_templates:
                template = CommitTemplate(**template_data)
                db.session.add(template)
            
            db.session.commit()

