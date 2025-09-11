# AutoCommit User Guide

*Comprehensive guide to using AutoCommit for intelligent Git workflow automation*

**Developed by Alqudimi Technology - All rights reserved**

## Table of Contents

1. [Getting Started](#getting-started)
2. [Dashboard Overview](#dashboard-overview)
3. [Repository Management](#repository-management)
4. [Commit Message Generation](#commit-message-generation)
5. [Automation Rules](#automation-rules)
6. [Reports and Analytics](#reports-and-analytics)
7. [Settings and Configuration](#settings-and-configuration)
8. [Best Practices](#best-practices)
9. [Troubleshooting](#troubleshooting)

## Getting Started

### First Time Setup

When you first access AutoCommit, you'll need to configure your basic settings and connect your GitHub account.

#### 1. GitHub Integration

Navigate to **Settings → Integrations** and configure your GitHub connection:

- **GitHub Username**: Your GitHub username
- **Personal Access Token**: Generate a token with `repo`, `read:user`, and `read:org` permissions
- **Default Repository Settings**: Configure default automation settings for new repositories

#### 2. OpenAI Configuration

For AI-powered commit message generation, configure your OpenAI API key:

- Go to **Settings → Integrations**
- Add your OpenAI API key
- Select your preferred model (GPT-3.5-turbo or GPT-4)

#### 3. Notification Setup

Configure notification preferences:

- **Email Notifications**: Set up SMTP settings for email alerts
- **Slack Integration**: Add webhook URL for Slack notifications
- **Notification Types**: Choose which events trigger notifications

### Navigation

AutoCommit features an intuitive sidebar navigation:

- **Dashboard**: Overview of your development activity
- **Repositories**: Manage your GitHub repositories
- **Commit Generator**: Generate intelligent commit messages
- **Reports**: View analytics and generate reports
- **Automation**: Create and manage automation rules
- **Settings**: Configure application preferences

## Dashboard Overview

The dashboard provides a comprehensive overview of your development activity across all connected repositories.

### Key Metrics

The dashboard displays four primary metrics:

1. **Total Commits**: Number of commits across all repositories
2. **Active Repositories**: Repositories with recent activity
3. **Contributors**: Number of active contributors
4. **Weekly Growth**: Percentage change in activity

### Activity Charts

#### Weekly Activity Chart

Displays commits, issues, and pull requests over the past week, helping you identify patterns in development activity.

#### Top Repositories Chart

Shows the most active repositories by commit count, helping you focus on high-activity projects.

### Recent Activity Feed

The activity feed shows real-time updates including:

- New commits with AI-generated messages
- Automatically closed issues
- Merged pull requests
- Triggered automation rules

### Repository Overview

Quick overview of your most active repositories with:

- Commit counts
- Contributor numbers
- Repository status (active, maintenance, archived)
- Quick action buttons

## Repository Management

The Repositories section allows you to manage all your GitHub repositories from a centralized interface.

### Adding Repositories

1. Click **Add Repository** button
2. Enter the GitHub repository URL
3. Configure initial automation settings
4. Click **Add Repository** to complete

### Repository Cards

Each repository is displayed as a card containing:

#### Basic Information
- Repository name and description
- Programming language with color indicator
- Star count and contributor count
- Last commit timestamp
- Privacy status (public/private)

#### Automation Settings

Toggle switches for each repository:

- **Auto Commit Messages**: Enable AI-generated commit messages
- **Auto Issue Management**: Automatically manage issues based on commits
- **Auto PR Management**: Automate pull request workflows
- **Weekly Reports**: Generate automated weekly reports

#### Actions

- **View on GitHub**: Open repository in GitHub
- **Settings**: Configure detailed repository settings
- **Delete**: Remove repository from AutoCommit

### Filtering and Search

Use the search and filter options to find specific repositories:

- **Search**: Search by repository name or description
- **Status Filter**: Filter by active, maintenance, or archived status
- **Language Filter**: Filter by programming language

## Commit Message Generation

The Commit Generator is the core feature of AutoCommit, providing AI-powered commit message generation.

### Input Methods

#### Git Diff Input

1. Select the **Git Diff** tab
2. Paste your `git diff` output into the text area
3. The AI will analyze the code changes to generate appropriate messages

#### File List Input

1. Select the **File List** tab
2. List the files you've changed, one per line
3. Provide brief descriptions of changes if needed

### Generation Settings

#### Message Templates

Choose from several commit message formats:

- **Conventional Commits**: Standard format with type prefixes (`feat:`, `fix:`, etc.)
- **Angular Style**: Angular team's commit convention
- **Gitmoji**: Emoji-based commit messages
- **Simple**: Clear, concise descriptions without prefixes

#### Number of Messages

Use the slider to specify how many alternative messages to generate (1-5).

### Generated Messages

Each generated message includes:

- **Message Text**: The actual commit message
- **Description**: Explanation of what the commit does
- **Copy Button**: One-click copying to clipboard
- **Template Badge**: Shows which template was used

### Best Practices for Better Results

- Include complete git diff output for more accurate messages
- Use descriptive file names and clear code changes
- Choose templates that match your project's conventions
- Review and customize generated messages before committing

## Automation Rules

Automation Rules allow you to create custom workflows that respond to repository events automatically.

### Rule Types

#### PR Reviewer Assignment

Automatically assign reviewers to pull requests based on:

- File patterns (e.g., `/src/components/**`)
- Branch patterns (e.g., `feature/*`, `fix/*`)
- Author or team membership

#### Issue Management

Automatically manage issues by:

- Closing issues when commits reference them
- Assigning team members based on labels
- Adding comments with status updates

#### PR Labeling

Automatically add labels to pull requests based on:

- Size of changes (lines added/removed)
- Files modified
- Branch naming conventions

#### Notifications

Send notifications to Slack or email when:

- Critical issues are created
- Pull requests are ready for review
- Automation rules are triggered

### Creating Rules

1. Click **Create Rule** button
2. Fill in basic information:
   - **Rule Name**: Descriptive name for the rule
   - **Description**: What the rule does
   - **Rule Type**: Select from available types
   - **Repository**: Choose target repository or "All"

3. Configure conditions (when the rule triggers)
4. Define actions (what happens when triggered)
5. Save the rule

### Managing Rules

Each rule displays:

- **Status Toggle**: Enable/disable the rule
- **Trigger Statistics**: How often the rule has been triggered
- **Last Triggered**: When the rule last ran
- **Edit/Delete Actions**: Modify or remove the rule

## Reports and Analytics

The Reports section provides comprehensive analytics about your development activity.

### Report Filters

Configure reports using:

- **Repository Selection**: All repositories or specific ones
- **Time Period**: Last week, month, quarter, or custom range
- **Date Range Picker**: For custom time periods

### Key Metrics

#### Performance Indicators

- **Total Commits**: Commit count for the selected period
- **Issues Resolved**: Number of closed issues
- **Pull Requests**: PR activity metrics
- **Contributors**: Active contributor count

#### Trend Analysis

- **Growth Percentages**: Compare with previous periods
- **Activity Patterns**: Identify peak development times
- **Contributor Trends**: Track team productivity

### Charts and Visualizations

#### Daily Activity Chart

Line chart showing commits, issues, and pull requests over time, helping identify:

- Development patterns
- Peak activity periods
- Team productivity trends

#### Commit Types Distribution

Pie chart breaking down commits by type:

- Feature additions (`feat`)
- Bug fixes (`fix`)
- Documentation (`docs`)
- Refactoring (`refactor`)

#### Top Contributors

Bar chart showing most active contributors with:

- Commit counts
- Lines added/removed
- Contribution percentages

### Report Generation

#### Automated Reports

- **Weekly Reports**: Automatically generated every Monday
- **Monthly Reports**: Generated on the first of each month
- **Custom Schedules**: Set up custom report generation

#### Manual Reports

1. Configure filters and date range
2. Click **Generate Report**
3. Choose format (PDF, CSV, JSON)
4. Download or email the report

### Recent Reports

View previously generated reports with:

- Report name and time period
- Generation timestamp
- File size and format
- Download button

## Settings and Configuration

The Settings section allows you to customize AutoCommit to your preferences.

### Profile Settings

#### Personal Information

- **Full Name**: Your display name
- **Email Address**: Primary email for notifications
- **Avatar URL**: Profile picture URL
- **Timezone**: Your local timezone for scheduling

### Integration Settings

#### GitHub Integration

- **Username**: GitHub username
- **Personal Access Token**: API access token
- **Connection Status**: Shows if GitHub is properly connected

#### Slack Integration

- **Webhook URL**: Slack incoming webhook URL
- **Default Channel**: Channel for notifications
- **Connection Status**: Slack integration status

### Notification Preferences

#### Notification Channels

- **Email Notifications**: Enable/disable email alerts
- **Slack Notifications**: Enable/disable Slack messages
- **Desktop Notifications**: Browser notification support

#### Event Types

Choose which events trigger notifications:

- **Commit Messages Generated**: AI generates new commit messages
- **Issues Automatically Closed**: Issues closed by automation
- **Pull Requests Merged**: PR merge notifications
- **Weekly Reports Generated**: Report generation alerts

### Appearance Settings

#### Theme Options

- **Light Theme**: Traditional light interface
- **Dark Theme**: Dark mode for low-light environments
- **System**: Follow system theme preference

#### Language Settings

- **Interface Language**: Choose your preferred language
- **Date/Time Format**: Customize date and time display

### Security Settings

#### Authentication

- **Two-Factor Authentication**: Enable 2FA for additional security
- **Session Timeout**: Automatic logout after inactivity
- **Password Change**: Update your account password

### Automation Defaults

Configure default settings for new repositories:

- **Auto Commit Messages**: Enable by default
- **Auto Issue Management**: Default issue automation
- **Auto PR Management**: Default PR automation
- **Weekly Reports**: Default report generation

## Best Practices

### Repository Organization

#### Naming Conventions

- Use clear, descriptive repository names
- Follow consistent naming patterns across projects
- Include project type or technology in names when helpful

#### Branch Strategy

- Use feature branches for new development
- Implement pull request workflows
- Protect main/master branches with required reviews

### Commit Message Quality

#### Writing Effective Commits

- Use the imperative mood ("Add feature" not "Added feature")
- Keep the first line under 50 characters
- Provide detailed descriptions for complex changes
- Reference issues and pull requests when relevant

#### Template Selection

- **Conventional Commits**: Best for open source projects
- **Angular Style**: Good for large teams with strict conventions
- **Gitmoji**: Suitable for visual, emoji-friendly teams
- **Simple**: Ideal for small teams or personal projects

### Automation Strategy

#### Rule Design

- Start with simple rules and gradually add complexity
- Test rules on less critical repositories first
- Monitor rule performance and adjust as needed
- Document rule purposes and expected behaviors

#### Notification Management

- Avoid notification fatigue by being selective
- Use different channels for different priority levels
- Set up escalation rules for critical issues
- Regularly review and clean up notification rules

### Team Collaboration

#### Onboarding New Team Members

- Provide access to AutoCommit documentation
- Set up consistent automation rules across team repositories
- Establish team conventions for commit messages and workflows
- Regular training sessions on new features and best practices

#### Code Review Process

- Use automation to assign appropriate reviewers
- Set up rules for different types of changes
- Implement automated checks before human review
- Track review metrics to improve process efficiency

## Troubleshooting

### Common Issues

#### GitHub Connection Problems

**Symptoms**: Repository sync failures, API errors

**Solutions**:
1. Verify GitHub token has correct permissions
2. Check token expiration date
3. Ensure repository access permissions
4. Test connection in Settings → Integrations

#### Commit Generation Failures

**Symptoms**: No messages generated, API errors

**Solutions**:
1. Verify OpenAI API key is valid and has credits
2. Check diff input format and completeness
3. Try different message templates
4. Reduce number of requested messages

#### Automation Rules Not Triggering

**Symptoms**: Rules show as active but don't execute

**Solutions**:
1. Check rule conditions match actual events
2. Verify repository webhook configuration
3. Review rule logs for error messages
4. Test rules with simple conditions first

#### Performance Issues

**Symptoms**: Slow loading, timeouts

**Solutions**:
1. Check internet connection stability
2. Clear browser cache and cookies
3. Reduce number of repositories being monitored
4. Contact support for server-side issues

### Getting Help

#### Self-Service Resources

- **Documentation**: Comprehensive guides and API reference
- **FAQ**: Frequently asked questions and solutions
- **Community Forum**: User discussions and community support
- **Video Tutorials**: Step-by-step visual guides

#### Support Channels

- **GitHub Issues**: Report bugs and request features
- **Email Support**: Direct support for technical issues
- **Live Chat**: Real-time assistance during business hours
- **Enterprise Support**: Dedicated support for enterprise customers

#### Reporting Issues

When reporting issues, include:

1. **Environment Information**: Browser, OS, AutoCommit version
2. **Steps to Reproduce**: Detailed reproduction steps
3. **Expected vs Actual Behavior**: What should happen vs what happens
4. **Screenshots/Logs**: Visual evidence and error logs
5. **Repository Information**: Affected repositories (if applicable)

---

*This user guide is maintained by Alqudimi Technology. For the latest updates and additional resources, visit our [documentation portal](https://docs.alqudimi.tech/autocommit).*

