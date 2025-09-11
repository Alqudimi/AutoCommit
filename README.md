# AutoCommit - Intelligent Git Automation Platform

<div align="center">

![AutoCommit Logo](docs/assets/logo.png)

**Revolutionizing Git workflow automation with AI-powered commit message generation and intelligent repository management**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![React 18+](https://img.shields.io/badge/react-18+-blue.svg)](https://reactjs.org/)
[![Flask 2.3+](https://img.shields.io/badge/flask-2.3+-green.svg)](https://flask.palletsprojects.com/)

*Developed by [Alqudimi Technology](https://alqudimi.tech) - All rights reserved*

</div>

## 馃殌 Overview

AutoCommit is a comprehensive Git automation platform that leverages artificial intelligence to streamline development workflows. Built with modern web technologies, it provides intelligent commit message generation, automated issue management, pull request automation, and comprehensive analytics for development teams.

### Key Features

- **馃 AI-Powered Commit Messages**: Generate meaningful, conventional commit messages using advanced language models
- **馃搳 Repository Analytics**: Comprehensive insights into development activity, contributor performance, and project health
- **鈿� Automation Rules**: Create custom workflows for issue management, PR reviews, and notifications
- **馃敆 GitHub Integration**: Seamless integration with GitHub repositories and workflows
- **馃搱 Performance Reports**: Automated generation of weekly, monthly, and custom reports
- **馃敂 Smart Notifications**: Slack and email notifications for important events
- **馃帹 Modern UI**: Responsive, dark-mode enabled interface built with React and Tailwind CSS

## 馃搵 Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [API Documentation](#api-documentation)
- [Features](#features)
- [Architecture](#architecture)
- [Contributing](#contributing)
- [License](#license)
- [Support](#support)

## 馃洜 Installation

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- Git
- GitHub account with personal access token

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Alqudimi/AutoCommit.git
   cd AutoCommit
   ```

2. **Set up Python virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Initialize the database**
   ```bash
   python -c "from app import create_app; from models import init_db; app = create_app(); init_db(app)"
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd ../frontend
   ```

2. **Install Node.js dependencies**
   ```bash
   npm install
   # or
   pnpm install
   ```

3. **Start the development server**
   ```bash
   npm run dev
   # or
   pnpm run dev
   ```

## 馃殌 Quick Start

### 1. Start the Backend Server

```bash
cd backend
python app.py
```

The API server will start on `http://localhost:5000`

### 2. Start the Frontend Development Server

```bash
cd frontend
npm run dev
```

The web application will be available at `http://localhost:5173`

### 3. Configure Your First Repository

1. Open the web application in your browser
2. Navigate to the "Repositories" section
3. Click "Add Repository" and enter your GitHub repository URL
4. Configure automation settings for the repository
5. Start generating intelligent commit messages!

## 鈿欙笍 Configuration

### Environment Variables

Create a `.env` file in the backend directory with the following variables:

```env
# Flask Configuration
FLASK_ENV=development
SECRET_KEY=your-secret-key-here

# Database Configuration
DATABASE_URL=sqlite:///autocommit.db

# GitHub Integration
GITHUB_TOKEN=your-github-personal-access-token

# OpenAI Configuration
OPENAI_API_KEY=your-openai-api-key

# Slack Integration (Optional)
SLACK_WEBHOOK_URL=your-slack-webhook-url

# Email Configuration (Optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### GitHub Token Setup

1. Go to GitHub Settings 鈫� Developer settings 鈫� Personal access tokens
2. Generate a new token with the following permissions:
   - `repo` (Full control of private repositories)
   - `read:user` (Read user profile data)
   - `read:org` (Read organization data)

### OpenAI API Key

1. Visit [OpenAI API](https://platform.openai.com/api-keys)
2. Create a new API key
3. Add it to your `.env` file

## 馃摎 API Documentation

### Authentication

All API endpoints require authentication using JWT tokens or API keys.

### Core Endpoints

#### Repositories

- `GET /api/repositories` - List all repositories
- `POST /api/repositories` - Add a new repository
- `GET /api/repositories/{id}` - Get repository details
- `PUT /api/repositories/{id}` - Update repository settings
- `DELETE /api/repositories/{id}` - Remove repository

#### Commit Generation

- `POST /api/commit/generate` - Generate commit messages
- `GET /api/commit/templates` - List available templates
- `POST /api/commit/templates` - Create custom template

#### Reports

- `GET /api/reports` - List available reports
- `POST /api/reports/generate` - Generate new report
- `GET /api/reports/{id}/download` - Download report

#### Automation Rules

- `GET /api/automation/rules` - List automation rules
- `POST /api/automation/rules` - Create new rule
- `PUT /api/automation/rules/{id}` - Update rule
- `DELETE /api/automation/rules/{id}` - Delete rule

For detailed API documentation, visit `/docs` when the server is running.

## 鉁� Features

### Intelligent Commit Message Generation

AutoCommit analyzes your code changes and generates meaningful commit messages following conventional commit standards:

- **Conventional Commits**: `feat:`, `fix:`, `docs:`, `style:`, `refactor:`, `test:`, `chore:`
- **Angular Style**: `type(scope): description`
- **Gitmoji**: Emoji-based commit messages
- **Custom Templates**: Create your own commit message formats

### Repository Management

- **Multi-repository support**: Manage multiple GitHub repositories from a single dashboard
- **Automation settings**: Configure per-repository automation rules
- **Real-time synchronization**: Stay updated with the latest repository changes
- **Branch management**: Monitor and manage different branches

### Analytics and Reporting

- **Development metrics**: Track commits, issues, pull requests, and contributor activity
- **Performance insights**: Identify bottlenecks and improvement opportunities
- **Custom reports**: Generate reports for specific time periods and metrics
- **Export capabilities**: Download reports in PDF, CSV, and JSON formats

### Automation Workflows

Create powerful automation rules for:

- **Pull Request Management**: Auto-assign reviewers, add labels, request changes
- **Issue Management**: Auto-close issues, assign team members, add comments
- **Notifications**: Send alerts to Slack, email, or other communication channels
- **Code Quality**: Trigger code reviews, run tests, enforce standards

## 馃彈 Architecture

AutoCommit follows a modern microservices architecture:

### Backend (Python/Flask)

- **API Layer**: RESTful API built with Flask
- **Service Layer**: Business logic and integrations
- **Data Layer**: SQLAlchemy ORM with SQLite/PostgreSQL
- **Integration Layer**: GitHub API, OpenAI API, Slack API

### Frontend (React/TypeScript)

- **Component Architecture**: Reusable React components
- **State Management**: React hooks and context
- **UI Framework**: Tailwind CSS with shadcn/ui components
- **Routing**: React Router for navigation

### Key Technologies

- **Backend**: Python, Flask, SQLAlchemy, OpenAI API, GitHub API
- **Frontend**: React, TypeScript, Tailwind CSS, Vite
- **Database**: SQLite (development), PostgreSQL (production)
- **Authentication**: JWT tokens
- **Deployment**: Docker, Gunicorn, Nginx

## 馃 Contributing

We welcome contributions from the community! Please read our [Contributing Guide](docs/CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

### Development Setup

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes and add tests
4. Commit your changes: `git commit -m 'feat: add amazing feature'`
5. Push to the branch: `git push origin feature/amazing-feature`
6. Open a pull request

### Code Style

- **Python**: Follow PEP 8 guidelines
- **JavaScript/TypeScript**: Use ESLint and Prettier
- **Commit Messages**: Follow conventional commit format

## 馃搫 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 馃啒 Support

### Documentation

- [User Guide](docs/user-guide.md)
- [API Reference](docs/api-reference.md)
- [Deployment Guide](docs/deployment.md)
- [Troubleshooting](docs/troubleshooting.md)



### Commercial Support

For enterprise support, custom integrations, and professional services, contact [Alqudimi Technology].

---

<div align="center">

**Made with 鉂わ笍 by [Alqudimi Technology]**

*Empowering developers with intelligent automation*

</div>

